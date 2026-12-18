"""Generate the data files that power the static site.

Usage:  python tools/build_index.py

Outputs
-------
data/posts.js      window.BLOG_POSTS    one record per Markdown file in content/posts
data/projects.js   window.GH_PROJECTS   curated GitHub repositories, enriched by the API
data/projects.json cached API payload so the build stays reproducible offline

No third-party dependency is required. GitHub calls fall back to the local
cache, and commit dates fall back to file mtimes, when the repository or the
network is unavailable.
"""

from __future__ import annotations

import datetime
import json
import pathlib
import re
import subprocess
import sys
import urllib.error
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[1]
POSTS_DIR = ROOT / "content" / "posts"
DATA_DIR = ROOT / "data"
CACHE = DATA_DIR / "projects.json"
LEGACY_REPO = ROOT.parent / "model-blog"

GITHUB_USER = "hmyjyghh"

FRONTMATTER = re.compile(r"\A---\s*\n(.*?\n)---\s*\n", re.DOTALL)
FENCE = re.compile(r"^\s*(```|~~~)")
ATX_HEADING = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
MD_IMAGE = re.compile(r"!\[[^\]]*\]\([^)]*\)")
MD_LINK = re.compile(r"\[([^\]]*)\]\([^)]*\)")
CODE_SPAN = re.compile(r"`{1,3}([^`]*)`{1,3}")
STRONG = re.compile(r"\*\*(.*?)\*\*")
EMPHASIS = re.compile(r"[*_]{1,2}(?=\S)")
HTML_TAG = re.compile(r"</?[a-zA-Z!][^>]*>")

CATEGORIES: dict[str, dict[str, str]] = {
    "modelstudy": {
        "label": "大模型应用开发",
        "short": "LLM",
        "index": "M / 01",
        "blurb": "Transformer 原理、RAG 全链路、LangChain、Function Calling、微调与量化、vLLM 推理部署。",
    },
    "agent": {
        "label": "Agent 工程",
        "short": "Agent",
        "index": "A / 02",
        "blurb": "上下文工程、Agent 工程结构、技能与工具的边界，以及企业级 RAG 的落地拆解。",
    },
    "mcpstudy": {
        "label": "MCP",
        "short": "MCP",
        "index": "C / 03",
        "blurb": "MCP 协议本身、IDE 接入 MCP Server 的实操，以及值得用的 MCP 工具清单。",
    },
    "pystudy": {
        "label": "Python",
        "short": "Python",
        "index": "P / 04",
        "blurb": "语法细节、切片与推导式、类与魔术方法、异常与并发，numpy / pandas 的常用姿势。",
    },
    "algorithm": {
        "label": "算法",
        "short": "Algo",
        "index": "D / 05",
        "blurb": "排序、双指针、二分、动态规划、贪心、二叉树与链表的手写题与思路整理。",
    },
    "other": {
        "label": "工程工具链",
        "short": "Tools",
        "index": "T / 06",
        "blurb": "conda、uv、git、PyTorch、Transformers、SwanLab、LoRA 手撕——日常真正在用的那套。",
    },
    "react": {
        "label": "React",
        "short": "React",
        "index": "R / 07",
        "blurb": "React 基础与进阶、Context、状态管理方案对比与服务端渲染。",
    },
    "reactnative": {
        "label": "React Native",
        "short": "RN",
        "index": "N / 08",
        "blurb": "RN 环境搭建、新架构（JSI / Fabric / Turbo Modules）与踩坑记录。",
    },
    "vue": {
        "label": "Vue",
        "short": "Vue",
        "index": "V / 09",
        "blurb": "Vue2 与 Vue3 的差异、响应式原理、路由与状态管理、attrs 与 listeners。",
    },
}

# Titles that the first heading cannot recover reliably (notes start mid-outline).
TITLE_OVERRIDES: dict[str, str] = {
    "modelstudy/transformer-basic": "Transformer 架构与核心组件精读",
    "modelstudy/model-train-process": "从零训练一个大模型的完整流程",
    "modelstudy/666-多模态": "ViT 多模态分类：核心原理与 PyTorch 实现",
    "modelstudy/model-rag": "RAG 知识点清单",
    "modelstudy/rag-eval": "RAG 系统评估方法与指标",
    "modelstudy/peft": "大模型微调（PEFT）实践笔记",
    "modelstudy/prompts": "提示词工程学习笔记",
    "modelstudy/langchain-study": "LangChain 使用笔记",
    "modelstudy/vLLM-intro": "vLLM 与高效推理",
    "modelstudy/quantization": "模型量化笔记",
    "modelstudy/basic-knowledge": "大模型基础概念",
    "modelstudy/deepseek-search": "DeepSeek 与搜索增强",
    "modelstudy/rl": "强化学习基础",
    "pystudy/basic": "Python 基础",
    "pystudy/dict-knowledge": "Python 字典知识",
    "pystudy/sequence": "Python 序列",
    "pystudy/function": "Python 函数",
    "algorithm/sort": "排序算法",
    "algorithm/dynamic-plan": "动态规划",
    "algorithm/binary-search": "二分查找",
    "algorithm/binary-tree": "二叉树",
    "algorithm/double-pointer": "双指针算法",
    "algorithm/greedy": "贪心算法",
    "other/uv": "uv 使用指南",
    "other/conda": "Conda 使用",
    "other/git-operate": "git 操作命令",
    "other/resume": "简历与面试整理",
    "agent/rag": "企业级 RAG 如何处理 Word / PDF 等复杂文档",
    "agent/context-engineering": "上下文工程",
    "agent/ai-engineering": "Agent 工程结构",
    "react/status-manage": "React 状态管理方案",
    "react/react-context": "React Context 使用与原理",
    "react/react-advanced": "React 进阶笔记",
    "react/react-basic": "React 基础笔记",
    "react/react-relation": "React 生态关系梳理",
    "react/ssr": "React 服务端渲染",
    "vue/compare": "Vue 2.0 vs Vue 3.0",
    "vue/basicknowledge": "Vue 基础篇：常用知识点",
    "vue/vue-attrs-listeners": "Vue 的 attrs 与 listeners",
    "vue/vue-principle": "Vue 响应式原理",
    "vue/vue-router": "前端路由原理解析与实现",
    "vue/vue-status": "Vue 状态管理",
    "vue/vue3-basic": "Vue3 基础",
    "vue/vue3-impl": "Vue3 编译器与实现原理",
    "vue/vuex": "Vuex 核心概念",
    "vue/misnotes": "Vue 杂记",
    "vue/ssr": "Vue 服务端渲染",
    "pystudy/0307": "Python 练习：0307",
    "pystudy/1229": "Python 笔记：1229",
    "other/using-packages": "PyTorch 框架使用",
    "other/excellentarticles": "优秀的参考文档合集",
    "algorithm/daily_study": "每日算法学习",
    "algorithm/algo-temp": "算法临时记录",
    "modelstudy/temp": "模型学习笔记（临时）",
    "modelstudy/temp2": "模型学习笔记（临时 2）",
    "modelstudy/11-29": "流式读取响应笔记",
    "modelstudy/123": "Milvus 向量检索请求封装",
    "modelstudy/25-12-01": "微调练习笔记",
    "modelstudy/function-calling": "Function Calling 核心概念与实现",
    "modelstudy/project-study": "混合检索项目笔记",
    "modelstudy/model-optimize": "高效部署 LLMs 与推理优化",
    "modelstudy/rag-react": "ReAct 与 RAG 的其他方式",
    "modelstudy/model-question": "阶段一：大模型应用常见问题",
    "modelstudy/model": "大模型应用开发构建",
    "modelstudy/transformer-related": "Transformer 相关源码阅读",
    "modelstudy/stage-four-chatbot": "阶段四实战作业：预训练模型问答",
    "modelstudy/lm_eval": "lm_eval 评测机制",
    "modelstudy/model-quantization": "模型量化（weight-only 方向）",
    "modelstudy/123": "Milvus AnnSearchRequest 参数封装",
    "pystudy/other": "Python 其他知识点",
    "pystudy/0307": "Python 练习：0307",
    "algorithm/666": "快速排序的时空复杂度分析",
    "algorithm/algo-temp": "算法临时记录",
    "other/transformer-learn": "transformers 库里那些常用函数",
    "other/swanLab-info": "深度学习实验跟踪：SwanLab",
    "other/fine-tuning-adapters": "PEFT 之 Adapters 方法总结",
    "other/lora-0-1": "从 0 到 1 手撕 LoRA 类",
    "other/shizuku": "Shizuku 核心操作命令清单",
    "other/rag-question-compare": "RAG 问答准确率对比测试",
    "other/resume": "面试题库（二）",
    "other/pytorch-know": "PyTorch 框架知识点",
    "other/transformer-collect": "transformers 库学习哪些事",
    "modelstudy/quantization": "模型量化：PTQ 与 QAT",
    "algorithm/sort-copy": "排序算法（补记：冒泡 / 选择 / 插入）",
    "modelstudy/llms_generation_optimization-copy": "LLM 文本生成阶段（补记：KV Cache 与批处理）",
    "pystudy/10-06": "Python 练习：10-06",
    "pystudy/10-08": "Python 练习：10-08",
}

# Posts surfaced as long-form highlights on the home page, in display order.
PINNED: dict[str, str] = {
    "modelstudy/model-train-process": "从数据准备到评估的 12 个阶段，含训练配置与显存估算",
    "modelstudy/transformer-basic": "逐层拆解 Encoder / Decoder、多头注意力与位置编码",
    "agent/rag": "解析层、切块、向量库与召回策略的企业级处理方案",
    "agent/context-engineering": "把上下文当成有限资源来调度的工程方法",
    "modelstudy/peft": "LoRA / Prefix / P-Tuning 的选型与训练要点",
    "pystudy/python-collect": "Python 汇总笔记，高频考点一次讲清",
}

# Keyword rules for lightweight tagging, applied to title + excerpt.
TAG_RULES: list[tuple[str, re.Pattern]] = [
    ("RAG", re.compile(r"RAG|检索增强|向量|召回|chunk|分块|embedding", re.I)),
    ("LangChain", re.compile(r"langchain|langgraph|llamaindex", re.I)),
    ("Agent", re.compile(r"agent|智能体|function\s*calling|tool\s*call|mcp", re.I)),
    ("Transformer", re.compile(r"transformer|attention|self-?attention|位置编码|kv\s*cache", re.I)),
    ("微调", re.compile(r"微调|fine-?tun|lora|peft|prefix|sft|dpo|ppo|grpo|rlhf", re.I)),
    ("推理部署", re.compile(r"vllm|量化|quantiz|推理|部署|tensorrt|onnx|显存", re.I)),
    ("评估", re.compile(r"评估|评测|metric|benchmark|f1|bleu|rouge|lm_eval", re.I)),
    ("提示词", re.compile(r"提示词|prompt|指令", re.I)),
    ("Python", re.compile(r"python|装饰器|生成器|切片|推导式|asyncio|pandas|numpy", re.I)),
    ("算法", re.compile(r"算法|排序|动态规划|二分|双指针|链表|二叉树|贪心|复杂度", re.I)),
    ("前端", re.compile(r"vue|react|组件|状态管理|虚拟 ?DOM|diff|ssr|路由", re.I)),
    ("工程效率", re.compile(r"conda|uv|git|pip|环境|依赖|脚本|docker", re.I)),
]


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    """Return (frontmatter key-values, body)."""
    match = FRONTMATTER.match(text)
    if not match:
        return {}, text
    meta: dict[str, str] = {}
    for line in match.group(1).splitlines():
        if ":" not in line or line.lstrip().startswith("#"):
            continue
        key, _, value = line.partition(":")
        meta[key.strip().lower()] = value.strip().strip("'\"")
    return meta, text[match.end():]


def clean_inline(value: str) -> str:
    value = MD_IMAGE.sub("", value)
    value = MD_LINK.sub(r"\1", value)
    value = CODE_SPAN.sub(r"\1", value)
    value = STRONG.sub(r"\1", value)
    value = HTML_TAG.sub("", value)
    value = EMPHASIS.sub("", value)
    return re.sub(r"\s+", " ", value).strip(" -·:：")


def iter_prose(body: str):
    """Yield non-code lines of the document."""
    in_fence = False
    for line in body.splitlines():
        if FENCE.match(line):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        yield line


def strip_markdown(body: str, limit: int = 150) -> str:
    """Plain-text excerpt used for cards and search."""
    out: list[str] = []
    for line in iter_prose(body):
        stripped = line.strip()
        if not stripped or stripped.startswith((">", "|", "<!--", "$$")):
            continue
        heading = ATX_HEADING.match(stripped)
        if heading:
            if out:
                continue
            stripped = heading.group(2)
        text = clean_inline(stripped)
        text = re.sub(r"^\s*[-*+]\s+", "", text)
        text = re.sub(r"^\d+[.)、]\s*", "", text)
        text = re.sub(r"[#>*~]{1,}", " ", text)
        text = re.sub(r"\s+", " ", text).strip()
        if text:
            out.append(text)
        if len(" ".join(out)) > limit:
            break
    excerpt = " ".join(out)
    return excerpt[:limit].rstrip() + ("…" if len(excerpt) > limit else "")


# A heading such as `1. 关于zustand` or `#### 2.1 理解…` is a sub-item, not the
# document title; those are only used when nothing better exists.
SUB_ITEM = re.compile(r"^(?:[\d一二三四五六七八九十]+[.、)\]]|[（(]\d+[)）]|#{1,6}\s*\d|Step\s*\d|Q\d)", re.I)
LEADING_DECORATION = re.compile(r"^[\s\u2600-\u27BF\U0001F000-\U0001FAFF\u2B00-\u2BFF\uFE0F]+")


def extract_title(body: str, stem: str) -> str:
    """Prefer a top-level outline entry, then any heading, then the filename."""
    weak = ""
    fallback = ""
    for line in iter_prose(body):
        match = ATX_HEADING.match(line.strip())
        if not match:
            continue
        level = len(match.group(1))
        text = clean_inline(match.group(2))
        text = LEADING_DECORATION.sub("", text)
        if not text or len(text) > 60 or re.fullmatch(r"[\d.、\s-]+", text):
            continue
        if not SUB_ITEM.match(text):
            if level <= 3:
                return text
            weak = weak or text
        elif level <= 3:
            fallback = fallback or text
    return weak or fallback or humanize(stem)


def humanize(stem: str) -> str:
    """Fallback title from a filename such as `666-多模态` or `model-rag-pain`."""
    cleaned = re.sub(r"^\d+[-_]?", "", stem).replace("-", " ").replace("_", " ").strip()
    return cleaned or stem


def count_words(body: str) -> int:
    """CJK characters plus latin words — a fair proxy for reading effort."""
    joined = "\n".join(iter_prose(body))
    joined = MD_IMAGE.sub("", joined)
    cjk = len(re.findall(r"[\u4e00-\u9fff]", joined))
    latin = len(re.findall(r"[A-Za-z]+", joined))
    return cjk + latin


def detect_tags(text: str) -> list[str]:
    return [tag for tag, pattern in TAG_RULES if pattern.search(text)]


def legacy_nav_titles() -> dict[str, str]:
    """Read the old VuePress navigation to recover human-written titles.

    ``docs/.vuepress/config.js`` lists every published note as
    ``{ text: "检索增强生成RAG", link: "/modelstudy/rag" }``, including the ones
    that are commented out. Those labels beat any heading guessed from the body.
    """
    config = LEGACY_REPO / "docs" / ".vuepress" / "config.js"
    if not config.exists():
        return {}

    text = config.read_text(encoding="utf-8", errors="replace")
    pairs = re.findall(
        r"""\{\s*text:\s*(["'])(.*?)\1\s*,\s*link:\s*(["'])(/[^"']+)\3""",
        text,
        re.DOTALL,
    )
    titles: dict[str, str] = {}
    for _, label, _, link in pairs:
        parts = [part for part in link.strip("/").split("/") if part]
        if not parts:
            continue
        category, stem = parts[0], parts[-1]
        stem = re.sub(r"\.md$", "", stem)
        if len(parts) == 1 or not stem:
            continue
        titles.setdefault(f"{category}/{stem}", re.sub(r"\s+", " ", label).strip())
    print(f"nav titles recovered: {len(titles)}")
    return titles


def git_dates() -> dict[str, str]:
    """Last commit date per file, taken from the legacy VuePress repository."""
    if not (LEGACY_REPO / ".git").exists():
        return {}
    command = [
        "git",
        "-C",
        str(LEGACY_REPO),
        "-c",
        "core.quotepath=false",
        "log",
        "--no-merges",
        "--name-only",
        "--date=short",
        "--pretty=format:@%ad",
        "--",
        "docs",
    ]
    try:
        output = subprocess.run(command, capture_output=True, text=True, encoding="utf-8", timeout=120).stdout
    except (OSError, subprocess.SubprocessError) as error:
        print(f"  ! git history unavailable: {error}", file=sys.stderr)
        return {}

    dates: dict[str, str] = {}
    current = ""
    for line in output.splitlines():
        line = line.strip().strip('"')
        if line.startswith("@"):
            current = line[1:].strip()
        elif line.startswith("docs/") and current:
            dates.setdefault(line, current)
            # migrate.py renames `sort copy.md` to `sort-copy.md`; keep the
            # commit date reachable under the sanitized name as well.
            dates.setdefault(line.replace(" ", "-"), current)
    return dates


def build_posts() -> list[dict[str, object]]:
    history = git_dates()
    nav_titles = legacy_nav_titles()
    print(f"commit dates available for {len(history)} legacy files")

    posts: list[dict[str, object]] = []
    for path in sorted(POSTS_DIR.rglob("*.md")):
        relative = path.relative_to(POSTS_DIR).as_posix()
        identifier = relative[:-3]
        category = identifier.split("/", 1)[0]
        meta, body = parse_frontmatter(path.read_text(encoding="utf-8", errors="replace"))

        title = (
            TITLE_OVERRIDES.get(identifier)
            or nav_titles.get(identifier)
            or meta.get("title")
            or extract_title(body, path.stem)
        )
        words = count_words(body)
        excerpt = strip_markdown(body)
        updated = _normalize_date(meta.get("date") or history.get(f"docs/{relative}"))
        if not updated:
            updated = datetime.datetime.fromtimestamp(path.stat().st_mtime).strftime("%Y-%m-%d")

        posts.append(
            {
                "id": identifier,
                "category": category,
                "categoryLabel": CATEGORIES.get(category, {}).get("label", category),
                "title": title,
                "excerpt": excerpt or "（整理中的笔记，欢迎后续补充）",
                "words": words,
                "minutes": max(1, round(words / 400)),
                "updated": str(updated),
                "file": f"/content/posts/{relative}",
                "tags": detect_tags(f"{title} {excerpt}"),
                "pinned": identifier in PINNED,
                "pinNote": PINNED.get(identifier, ""),
            }
        )

    order = {key: index for index, key in enumerate(CATEGORIES)}
    posts.sort(key=lambda item: (order.get(str(item["category"]), 99), -_date_key(str(item["updated"])), str(item["title"])))
    return posts


def _normalize_date(value: str | None) -> str:
    """Keep only a YYYY-MM-DD part so git and frontmatter dates compare cleanly."""
    if not value:
        return ""
    match = re.search(r"(\d{4})[-/.](\d{1,2})[-/.](\d{1,2})", str(value))
    if not match:
        return ""
    year, month, day = (int(part) for part in match.groups())
    return f"{year:04d}-{month:02d}-{day:02d}"


def _date_key(value: str) -> int:
    digits = re.sub(r"\D", "", value)
    return int(digits[:8]) if len(digits) >= 8 else 0


# Curated "build in public" shelf shown on the home page.
# `status` drives the badge, `topics` drive the filter chips.
PROJECTS: list[dict[str, str]] = [
    {
        "repo": "build-in-public",
        "status": "开发中",
        "topics": "agent tools",
        "note": "把每天真实用到的解法做成 Agent Skill：视频字幕提取、Markdown 转思维导图、网页复制助手。",
        "highlights": "2 个可用技能 · 1 个浏览器扩展",
        "featured": "true",
    },
    {
        "repo": "skill-and-tool",
        "status": "开发中",
        "topics": "agent",
        "note": "Agent 项目里 skill 与 tool 的边界研究：什么时候写进提示词，什么时候封装成工具。",
        "highlights": "对照实验 · 结论笔记",
    },
    {
        "repo": "create-agent-scaffold",
        "status": "实验",
        "topics": "agent tools",
        "note": "create-agent 的 Node CLI 脚手架，一条命令生成 Agent 项目的目录与配置骨架。",
        "highlights": "Node CLI",
    },
    {
        "repo": "hmblog",
        "status": "已上线",
        "topics": "web",
        "note": "VuePress 版博客的线上产物，本次改版把它整体迁移到无构建的静态站点。",
        "highlights": "196 篇笔记 · GitHub Pages",
    },
    {
        "repo": "agent",
        "status": "维护中",
        "topics": "agent llm",
        "note": "qwen ai agent 迁移到 deepseek_agent 的实践仓库，含工具编排与推理链路。",
        "highlights": "Python",
    },
    {
        "repo": "NanoBanana-PPT-Skills",
        "status": "研究中",
        "topics": "agent tools",
        "note": "基于 AI 自动生成 PPT 图片与视频的技能实验，验证模板 + 智能转场的可行性。",
        "highlights": "Fork 研究",
    },
]


def fetch_repo(name: str) -> dict[str, object] | None:
    url = f"https://api.github.com/repos/{GITHUB_USER}/{name}"
    request = urllib.request.Request(url, headers={"User-Agent": "new-model-blog-builder", "Accept": "application/vnd.github+json"})
    try:
        with urllib.request.urlopen(request, timeout=20) as response:
            return json.loads(response.read().decode("utf-8", "replace"), strict=False)
    except (urllib.error.URLError, TimeoutError, OSError, json.JSONDecodeError) as error:
        print(f"  ! {name}: {error}", file=sys.stderr)
        return None


def build_projects() -> list[dict[str, object]]:
    cache: dict[str, dict[str, object]] = {}
    if CACHE.exists():
        cache = json.loads(CACHE.read_text(encoding="utf-8"))
        print(f"loaded cache for {len(cache)} repositories")

    refreshed = dict(cache)
    complete = True
    for item in PROJECTS:
        name = item["repo"]
        data = fetch_repo(name)
        if data is None:
            complete = False
            continue
        refreshed[name] = data

    DATA_DIR.mkdir(parents=True, exist_ok=True)
    if complete:
        CACHE.write_text(json.dumps(refreshed, ensure_ascii=False, indent=2), encoding="utf-8")
        print("repository cache refreshed")
    else:
        print("GitHub incomplete — falling back to cached metadata", file=sys.stderr)

    projects: list[dict[str, object]] = []
    for item in PROJECTS:
        meta = refreshed.get(item["repo"], {})
        projects.append(
            {
                "name": item["repo"],
                "url": f"https://github.com/{GITHUB_USER}/{item['repo']}",
                "description": item["note"],
                "apiDescription": str(meta.get("description") or "").strip(),
                "stars": int(meta.get("stargazers_count") or 0),
                "forks": int(meta.get("forks_count") or 0),
                "language": str(meta.get("language") or ""),
                "pushedAt": str(meta.get("pushed_at", ""))[:10],
                "status": item["status"],
                "topics": item["topics"].split(),
                "highlights": item.get("highlights", ""),
                "featured": item.get("featured") == "true",
                "isFork": bool(meta.get("fork")),
            }
        )
    return projects


def write_js(name: str, global_name: str, payload: object) -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    body = json.dumps(payload, ensure_ascii=False, indent=2)
    (DATA_DIR / name).write_text(
        f"// Generated by tools/build_index.py — do not edit by hand.\nwindow.{global_name} = {body};\n",
        encoding="utf-8",
        newline="\n",
    )
    print(f"wrote data/{name}")


def main() -> int:
    if not POSTS_DIR.exists():
        print(f"missing {POSTS_DIR} — run tools/migrate.py first", file=sys.stderr)
        return 1

    posts = build_posts()
    write_js("posts.js", "BLOG_POSTS", posts)
    print(f"posts indexed: {len(posts)}")

    projects = build_projects()
    write_js("projects.js", "GH_PROJECTS", projects)
    print(f"projects indexed: {len(projects)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())