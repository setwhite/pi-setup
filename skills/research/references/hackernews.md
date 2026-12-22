在技能目录查帖子、评论或热门榜：

```bash
uv run --no-project python ./scripts/hackernews-search.py '{"query":"rust async","count":5}'
uv run --no-project python ./scripts/hackernews-search.py '{"query":"python","type":"comment"}'
uv run --no-project python ./scripts/hackernews-search.py '{"mode":"top"}'
```

引用讨论时附日期和 HN 链接。热度不代表可信度。
