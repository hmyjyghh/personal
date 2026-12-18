### ⚙️ 核心操作命令清单

你可以通过任何支持 Shizuku 的终端工具或自动化应用执行以下命令。

| 操作目标 | 操作命令 (Shell Command) | 原理与说明 |
| :--- | :--- | :--- |
| **开关 Wi-Fi** | 开启：<br>```adb shell svc wifi enable```<br>关闭：<br>```adb shell svc wifi disable``` | `svc` 命令用于直接控制 Wi-Fi 服务，**推荐使用**，执行后立即生效。 |
| 查看 Wi-Fi 状态 | ```adb shell settings get global wifi_on``` | 返回 `1` 表示开启，`0` 表示关闭。 |
| **开关蓝牙** | 开启：<br>```adb shell settings put global bluetooth_on 1```<br>关闭：<br>```adb shell settings put global bluetooth_on 0``` | 修改全局设置的蓝牙开关。部分设备可能需要配合 `svc` 命令，但 `settings put` 是通用方法。 |
| 查看蓝牙状态 | ```adb shell settings get global bluetooth_on``` | 返回 `1` 表示开启，`0` 表示关闭。 |
| **调整屏幕亮度** | 设置亮度值：<br>```adb shell settings put system screen_brightness 150``` | 亮度值范围通常为 **0-255**。例如，128 为 50% 亮度，255 为最亮。 |
| 获取当前亮度 | ```adb shell settings get system screen_brightness``` | 查看当前的亮度数值。 |
| **开关自动亮度** | 开启自动亮度：<br>```adb shell settings put system screen_brightness_mode 1```<br>关闭自动亮度：<br>```adb shell settings put system screen_brightness_mode 0``` | `1` 代表开启自动调节，`0` 代表关闭。**注意**：关闭自动亮度后，手动设置的亮度值才会生效。 |


`input` 命令家族很强大，除了 `tap`，还有这些常用的"亲戚"，可以实现更多自动化操作：

| 操作 | 命令示例 | 作用 |
| :--- | :--- | :--- |
| **点击Home键** | `input keyevent 3` | 返回桌面。 |
| **点击返回键** | `input keyevent 4` | 返回上一级页面。 |
| **滑动屏幕** | `input swipe 200 1000 200 300` | 从坐标 (200,1000) 滑动到 (200,300)，常用于上下滑动列表。 |
| **输入文本** | `input text "Hello"` | 在当前焦点输入框中输入文字（**不支持中文**）。 |
| **长按** | `input swipe 500 1000 500 1000 2000` | 在同一个坐标上滑动并保持一段时间（单位毫秒），即可模拟长按。 |






