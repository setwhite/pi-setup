---
name: rules-design
disable-model-invocation: true
description: 约束模块边界、公开接口和并发状态。
---

# 架构与设计规则

- Vertical Slice：按领域功能划分模块，不按技术层分目录。用领域名替代 utils、common、helpers、misc
- Deep Module：只公开必要的接口与生命周期，跨模块调用只走公开入口
- Deletion Test：移除模块后，复杂度散入调用方就保留封装；复杂度消失就去掉薄包装
- 抽象边界：有两个真实实现或变化方向再抽接口
- 状态归属：缩小可变状态作用域，让新人 30 秒内看清来源和写入方
- Functional Core, Imperative Shell：核心逻辑写纯函数，IO、时钟与随机推到外层
- 并发写入：优先按写入者隔离文件、key 或状态目录，读取时合并。业务要求单一写入者时，再用锁或原子操作保证互斥
- 失败路径：明确空值、超时、部分失败与并发冲突的处理方式，以及重试是否幂等
- 兼容性：改公开契约前找出现有调用方、持久化数据和升级顺序。不能同步切换时用 Expand-Contract
