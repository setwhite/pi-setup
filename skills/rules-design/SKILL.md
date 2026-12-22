---
name: rules-design
description: 划分业务模块，评估模块边界和抽象是否合适。
disable-model-invocation: true
---

- Vertical Slice：按业务能力划分模块，模块内按需分层
- Deep Module：用简单稳定的接口隐藏复杂性
- Deletion Test：去掉这层抽象，复杂性会消失，还是转移给调用方？
