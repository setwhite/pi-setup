# Hacker News 检索

脚本 `scripts/hackernews-search.py` 在本 skill 目录下，只用 Python 标准库，无需 token。

```bash
uv run python scripts/hackernews-search.py '{"query":"rust async","count":5}'
uv run python scripts/hackernews-search.py '{"query":"python","count":5,"type":"comment"}'
uv run python scripts/hackernews-search.py '{"mode":"top","count":10}'
```

参数见 `uv run --no-project python scripts/hackernews-search.py --help`。搜索用 Algolia，Feed 用 Firebase。搜索失败时不把热门帖子当作搜索结果。

- 展示：每条列标题、分数、评论数、日期与 HN 链接，末尾附总结果数
