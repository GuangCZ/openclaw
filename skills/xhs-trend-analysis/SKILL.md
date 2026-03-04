# 小红书「韩系手机壳」趋势分析 Skill

每天自动抓取小红书数据并生成趋势分析报告。

## 功能

- 🤖 自动抓取小红书「韩系手机壳」关键词数据
- 📊 抓取数量：500 条（综合排序）
- 🔄 自动去重（按 note_id）
- 📈 生成每日趋势分析报告（Markdown 格式）
- ⏰ 每天自动执行

## 数据输出

- **原始数据**：`MediaCrawler/data/xhs/csv/YYYY-MM-DD/`
- **分析报告**：`MediaCrawler/data/xhs/csv/YYYY-MM-DD/趋势分析_YYYY-MM-DD.md`
- **去重数据**：`MediaCrawler/data/xhs/csv/YYYY-MM-DD/去重数据_YYYY-MM-DD.csv`

## 报告内容

1. 大盘数据概览（平均点赞、收藏、爆款率）
2. 颜色热度分析
3. 风格热度分析
4. 赞藏比 Top 10
5. 高频词汇
6. 趋势洞察
7. 选品建议

## 使用方法

### 手动执行
```
推送小红书趋势分析
```

### 自动执行
每天早上自动执行（需配置 cron）

## 技术实现

- 脚本位置：`~/Documents/GitHub/openclaw/skills/xhs-trend-analysis/analyze.py`
- 调用 MediaCrawler 进行数据抓取
- 使用 pandas 进行数据分析

## 配置修改

如需修改抓取关键词或数量，编辑 `analyze.py` 中的参数：
- `--keywords`: 搜索关键词（默认：韩系手机壳）
- `head(500)`: 抓取数量
