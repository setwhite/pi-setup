---
name: rules-design
disable-model-invocation: true
description: 约束模块边界、公开接口和并发状态。
---

# 架构与设计规则

- Vertical Slice：按共同变化的业务行为组织代码。用领域名替代 utils、common、helpers、misc
- Deep Module：用小接口隐藏易变的实现。跨模块调用只走公开入口
- Deletion Test：去掉封装后，复杂度散入调用方就保留；复杂度消失就去掉
- 有两个真实实现或明确的变化方向再抽接口
- Parse, Don't Validate：在系统边界解析输入，内部传递已验证的类型
- Make Illegal States Unrepresentable：用枚举、联合类型或状态机排除非法组合
- Functional Core, Imperative Shell：核心逻辑用纯函数，IO、时钟和随机放在外层
- Single Writer：优先按写入者隔离状态，读取时合并。必须共享写入时用锁或原子操作
- 失败路径：明确空值、超时、部分失败与并发冲突的处理方式，以及重试是否幂等
- Expand-Contract：先查调用方、持久化数据和升级顺序。无法同步切换时先兼容新旧版本，迁移后再移除旧版
