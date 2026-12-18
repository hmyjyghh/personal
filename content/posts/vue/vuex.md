## vuex的性能问题

使用vuex存了一个数组list（数组长度最大为几百个）,并且设置有一个计时器，每3s请求下数据，list里面的数据有可能会更新，也有可能不会更新。
两种方式操作这个list：
1、一种是每次直接commit到vuex，对vuex操作太频繁了，会有什么影响？
2、还有一种是利用every判断是否有更新，有更新在commit到vuex




https://blog.csdn.net/weixin_33834910/article/details/88961896?spm=1001.2101.3001.6650.8&utm_medium=distribute.pc_relevant.none-task-blog-2%7Edefault%7EBlogCommendFromBaidu%7ERate-8.pc_relevant_default&depth_1-utm_source=distribute.pc_relevant.none-task-blog-2%7Edefault%7EBlogCommendFromBaidu%7ERate-8.pc_relevant_default&utm_relevant_index=11