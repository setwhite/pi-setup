- 合并或下线：旧入口有明确去向，引用、附件和未完任务仍可用
- 发现：以目标运行时加载的名称、冲突和自动可见列表为准
- 选择：用独立会话的读取记录判断漏选和误选。区分自动选择与显式调用 `/skill:<name>`
- 效果：比较有无技能时的表现，见 ../../correct/references/context.md

各项分别标明通过、失败或未测。

在技能目录检查实际安装布局的结构和引用：

```bash
uv run --no-project python ./scripts/validate_skills.py "<技能根目录>"
```

校验器回归测试：

```bash
uv run --no-project python -B ./scripts/test_validate_skills.py
```
