#!/usr/bin/env python3
"""
AI 新闻推送脚本 v3.0
获取最新 AI 行业新闻 - 10+条带摘要
"""

import json
import sys
import requests
from datetime import datetime
from typing import List, Dict
import re

# 修复 Windows 下的 emoji 输出问题
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')


def fetch_hackernews_ai() -> List[Dict]:
    """从 Hacker News 获取 AI 新闻"""
    news = []
    try:
        response = requests.get(
            "https://hacker-news.firebaseio.com/v0/topstories.json",
            timeout=10
        )
        if response.status_code == 200:
            story_ids = response.json()[:80]
            for story_id in story_ids[:20]:
                story_response = requests.get(
                    f"https://hacker-news.firebaseio.com/v0/item/{story_id}.json",
                    timeout=5
                )
                if story_response.status_code == 200:
                    story = story_response.json()
                    title = story.get("title", "").lower()
                    if any(kw in title for kw in ["ai", "gpt", "llm", "openai", "anthropic", "machine learning", "deep learning", "neural", "claude", "gemini", "mistral", "llama"]):
                        news.append({
                            "title": story.get("title", ""),
                            "url": story.get("url", f"https://news.ycombinator.com/item?id={story_id}"),
                            "source": "Hacker News",
                            "points": story.get("score", 0),
                            "desc": story.get("text", "")[:200] if story.get("text") else ""
                        })
                    if len(news) >= 8:
                        break
    except Exception as e:
        print(f"Error fetching HN: {e}")
    return news


def fetch_github_trending() -> List[Dict]:
    """获取 GitHub AI 热门项目"""
    projects = []
    try:
        response = requests.get(
            "https://api.github.com/search/repositories?q=AI+OR+GPT+OR+llm+OR+machine-learning+OR+openai+OR+anthropic&sort=stars&order=desc&per_page=15",
            headers={"Accept": "application/vnd.github.v3+json"},
            timeout=10
        )
        if response.status_code == 200:
            data = response.json()
            for item in data.get("items", [])[:8]:
                desc = item.get("description", "") or ""
                projects.append({
                    "title": f"⭐ {item.get('name', '')}",
                    "url": item.get("html_url", ""),
                    "source": f"GitHub ({item.get('language', '代码')})",
                    "desc": desc[:100],
                    "stars": item.get("stargazers_count", 0)
                })
    except Exception as e:
        print(f"Error fetching GitHub: {e}")
    return projects


def fetch_reddit_ai() -> List[Dict]:
    """从 Reddit r/Artificial 获取 AI 新闻"""
    news = []
    try:
        response = requests.get(
            "https://www.reddit.com/r/Artificial/top.json?limit=15",
            headers={"User-Agent": "Mozilla/5.0"},
            timeout=10
        )
        if response.status_code == 200:
            data = response.json()
            for item in data.get("data", {}).get("children", [])[:10]:
                post = item.get("data", {})
                title = post.get("title", "")
                if title and not post.get("is_self"):
                    news.append({
                        "title": title,
                        "url": "https://reddit.com" + post.get("permalink", ""),
                        "source": "Reddit r/Artificial",
                        "points": post.get("score", 0),
                        "desc": post.get("selftext", "")[:150] if post.get("selftext") else ""
                    })
    except Exception as e:
        print(f"Error fetching Reddit: {e}")
    return news


def generate_summary(item: Dict) -> str:
    """为新闻生成简短摘要"""
    title = item.get("title", "")
    desc = item.get("desc", "")
    
    if desc:
        # 清理HTML标签
        desc = re.sub(r'<[^>]+>', '', desc)
        desc = desc.replace('\n', ' ').strip()
        if len(desc) > 80:
            desc = desc[:80] + "..."
        return desc
    
    # 根据标题生成中文摘要
    title_lower = title.lower()
    if "openai" in title_lower:
        return "OpenAI 相关动态"
    elif "anthropic" in title_lower or "claude" in title_lower:
        return "Anthropic / Claude 最新消息"
    elif "google" in title_lower or "gemini" in title_lower:
        return "Google AI / Gemini 动态"
    elif "meta" in title_lower or "llama" in title_lower:
        return "Meta / Llama 最新进展"
    elif "microsoft" in title_lower:
        return "Microsoft AI 相关"
    elif "github" in title_lower or "code" in title_lower:
        return "AI 编程开发相关"
    elif "model" in title_lower or "training" in title_lower:
        return "AI 模型训练与研究"
    elif "robot" in title_lower or "agent" in title_lower:
        return "AI Agent / 机器人进展"
    else:
        return "AI 行业热点"


def translate_to_chinese(text: str) -> str:
    """简单的中文字典翻译"""
    # 常见AI/编程词汇翻译
    translations = {
        "your own personal ai assistant": "你的个人AI助手",
        "any os": "任何系统",
        "any platform": "任何平台",
        "the lobster way": "小龙虾方式",
        "an open source machine learning framework for everyone": "开源机器学习框架",
        "the vision of accessible ai for everyone": "让每个人都能使用AI的愿景",
        "to use and to build on": "使用和开发",
        "our mission is to": "我们的使命是",
        "fair-code workflow automation": "工作流自动化",
        "platform with native ai capabilities": "支持AI能力",
        "combine visual building with": "结合可视化构建",
        "custom code": "自定义代码",
        "get up and running with": "快速运行",
        "kimi-k2": "Kimi-K2",
        "glm-5": "GLM-5",
        "minimax": "MiniMax",
        "deepseek": "DeepSeek",
        "gpt-oss": "GPT开源",
        "qwen": "通义千问",
        "gemma": "Gemma",
        "and other models": "等模型",
        "stable diffusion web ui": "Stable Diffusion网页界面",
        "stable diffusion": "Stable Diffusion扩散模型",
        "the model-definition framework for": "模型定义框架",
        "state-of-the-art machine learning models": "最先进的机器学习模型",
        "in text": "文本",
        "image": "图像",
        "audio": "音频",
        "speech": "语音",
        "share, discover, and collect prompts": "分享、发现和收集提示词",
        "from the community": "来自社区",
        "free and open": "免费开源",
        "machine learning": "机器学习",
        "deep learning": "深度学习",
        "neural network": "神经网络",
        "natural language processing": "自然语言处理",
        "computer vision": "计算机视觉",
        "large language model": "大语言模型",
        "llm": "大语言模型",
        "transformer": "Transformer",
        "gpt": "GPT",
        "diffusion": "扩散模型",
        "agent": "智能体",
        "automation": "自动化",
        "workflow": "工作流",
        "open source": "开源",
        "framework": "框架",
        "library": "库",
        "api": "接口",
        "model": "模型",
        "training": "训练",
        "inference": "推理",
        "deployment": "部署",
        "prompt": "提示词",
        "chatbot": "聊天机器人",
        "virtual assistant": "虚拟助手",
        "text generation": "文本生成",
        "image generation": "图像生成",
        "code generation": "代码生成",
        "recommendation": "推荐系统",
        "reinforcement learning": "强化学习",
        "fine-tuning": "微调",
        "transfer learning": "迁移学习",
        "embedding": "嵌入向量",
        "tokenizer": "分词器",
        "pre-trained": "预训练",
        "fine-tuned": "微调后",
        "state-of-the-art": "最先进",
        "foundation model": "基础模型",
        "multimodal": "多模态",
        "vision": "视觉",
        "tts": "文本转语音",
        "stt": "语音转文本",
        "rag": "检索增强",
        "retrieval": "检索",
        "knowledge base": "知识库",
        "vector database": "向量数据库",
        "low-code": "低代码",
        "no-code": "无代码",
        "ai-powered": "AI驱动",
        "ai-generated": "AI生成",
        "generative": "生成式",
    }
    
    text_lower = text.lower()
    for eng, chi in translations.items():
        text_lower = text_lower.replace(eng, chi)
    
    # 清理残留的英文和多余空格
    import re
    text_lower = re.sub(r'\s+', ' ', text_lower)
    text_lower = text_lower.strip()
    
    return text_lower


def format_news_message(news_hn: List[Dict], news_reddit: List[Dict], projects: List[Dict]) -> str:
    """格式化新闻消息 - 至少10条"""
    date_str = datetime.now().strftime("%Y年%m月%d日")
    
    message = f"📰 **AI 热点速览 - {date_str}**\n"
    message += f"💡 今日精选 {len(news_hn) + len(news_reddit) + len(projects)} 条资讯\n\n"
    
    # GitHub 热门项目
    if projects:
        message += "🔥 **GitHub 热门项目** (Top 8)\n"
        for i, p in enumerate(projects[:8], 1):
            desc = p.get("desc", "")
            # 翻译成中文
            if desc:
                desc = translate_to_chinese(desc)
            stars = p.get("stars", 0)
            message += f"{i}. [{p['title']}]({p['url']})\n"
            if desc:
                message += f"   📝 {desc}\n"
            message += f"   ⭐ {stars:,} | {p['source']}\n\n"
    
    # Hacker News AI 新闻
    if news_hn:
        message += "📢 **Hacker News AI 热帖**\n"
        for i, n in enumerate(news_hn[:8], 1):
            title = n.get("title", "无标题")
            url = n.get("url", "")
            points = n.get("points", 0)
            summary = generate_summary(n)
            
            message += f"{i}. [{title}]({url})\n"
            message += f"   💡 {summary}\n"
            message += f"   👍 {points}\n\n"
    
    # Reddit AI 新闻
    if news_reddit:
        message += "� Reddit **r/Artificial** 热门\n"
        for i, n in enumerate(news_reddit[:5], 1):
            title = n.get("title", "无标题")[:50]
            url = n.get("url", "")
            points = n.get("points", 0)
            
            message += f"{i}. [{title}...]({url})\n"
            message += f"   👍 {points}\n\n"
    
    if not news_hn and not projects and not news_reddit:
        message += "😢 暂时获取不到最新资讯...\n\n"
    
    message += "---\n"
    message += "🤖 每天 10 点自动推送 · 随时说「推送 AI 新闻」获取"
    
    return message


def main():
    """主函数"""
    print("[*] 正在获取 AI 新闻...")
    
    news_hn = fetch_hackernews_ai()
    news_reddit = fetch_reddit_ai()
    projects = fetch_github_trending()
    
    message = format_news_message(news_hn, news_reddit, projects)
    print(message)
    return message


if __name__ == "__main__":
    main()
