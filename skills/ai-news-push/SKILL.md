# AI 新闻推送 Skill

每天早上 10 点自动推送最新 AI 新闻到你的飞书。

## 功能

- 🤖 自动抓取当天最新 AI 行业新闻
- 📊 包含 GitHub 热门 AI 项目（Hacker News 热帖）
- ⏰ 每天 10:00 自动执行
- 📱 推送到你的飞书

## 使用方法

### 手动触发
```
推送 AI 新闻
```

### 自动订阅
每天 10 点自动推送，已配置 ✅

## 技术实现

- 脚本位置: `~/Documents/GitHub/openclaw/skills/ai-news-push/fetch_news.py`
- Cron 配置: `~/.openclaw/cron/jobs.json`
- 定时: 每天 10:00 (Asia/Hong_Kong)
- 推送方式: Gateway cron delivery 到飞书

## 配置修改

如需修改时间，编辑 `~/.openclaw/cron/jobs.json` 中的 `schedule` 字段。

Cron 表达式格式: `分 时 日 月 周`
- `0 10 * * *` = 每天 10:00
- `0 7 * * *` = 每天 7:00
- `0 10 * * 1-5` = 工作日 10:00
