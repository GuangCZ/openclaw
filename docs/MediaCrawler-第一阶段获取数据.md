# 第一阶段：使用 MediaCrawler 获取小红书数据

基于开源项目 [MediaCrawler](https://github.com/NanmiCoder/MediaCrawler)（作者 NanmiCoder），完成小红书等平台的关键词搜索抓取。项目已处理 X-Sign 签名与反爬滑块等难点。

---

## 1. 获取项目

当前环境若未识别 `git`，可任选其一：

- **方式 A（推荐）**：安装 [Git for Windows](https://git-scm.com/download/win)，在终端执行：
  ```powershell
  cd C:\Users\36290\Documents\GitHub
  git clone https://github.com/NanmiCoder/MediaCrawler.git
  cd MediaCrawler
  ```

- **方式 B**：在浏览器打开 https://github.com/NanmiCoder/MediaCrawler ，点击 **Code → Download ZIP**，解压到 `C:\Users\36290\Documents\GitHub\MediaCrawler`，然后：
  ```powershell
  cd C:\Users\36290\Documents\GitHub\MediaCrawler
  ```

---

## 2. 配置环境

- **Python**：需要 **Python 3.9+**（项目推荐 3.11）。
- **Node.js**：若之后要爬抖音/知乎，需安装 Node.js ≥ 16。

### 方式一：使用 uv（项目推荐）

```powershell
cd C:\Users\36290\Documents\GitHub\MediaCrawler
# 安装 uv：https://docs.astral.sh/uv/getting-started/installation
uv sync
uv run playwright install
```

### 方式二：使用 Python 虚拟环境

```powershell
cd C:\Users\36290\Documents\GitHub\MediaCrawler
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
playwright install
```

---

## 3. 修改配置

编辑项目根目录下的 **`config/base_config.py`**，至少修改以下项：

| 配置项 | 说明 | 示例值 |
|--------|------|--------|
| `PLATFORM` | 目标平台 | `"xhs"`（小红书） |
| `KEYWORDS` | 搜索关键词，英文逗号分隔 | `"Blender教程,3D建模"` |
| `CRAWLER_TYPE` | 抓取类型 | `"search"`（关键词搜索） |
| `LOGIN_TYPE` | 登录方式 | `"qrcode"`（扫码）或 `"cookie"` |
| `SAVE_DATA_OPTION` | 输出格式（要 CSV 时必改） | `"csv"` |
| `CRAWLER_MAX_NOTES_COUNT` | 最多抓取笔记条数 | 如 `20`（按需） |

**示例片段**（仅展示需改的几行）：

```python
PLATFORM = "xhs"
KEYWORDS = "Blender教程,3D建模"
LOGIN_TYPE = "qrcode"   # 或 "cookie" 并填写下方 COOKIES
COOKIES = ""           # 若用 cookie 登录，在此填入网页版 Cookie
CRAWLER_TYPE = "search"
SAVE_DATA_OPTION = "csv"   # 默认是 json，要规整的 .csv 请改为 csv
```

- **扫码登录**：保持 `LOGIN_TYPE = "qrcode"`，运行后按提示用小红书 APP 扫码。
- **Cookie 登录**：在浏览器登录小红书网页版，从开发者工具复制 Cookie，填入 `COOKIES`，并设 `LOGIN_TYPE = "cookie"`。

其他选项（如是否爬评论、无头模式、代理等）在同一文件中有中文注释，可按需调整。

---

## 4. 运行抓取

### 方式一：每次执行前弹出输入框自定义关键词（推荐）

在项目根目录执行 `run_xhs.py`，会先弹出输入框让你输入关键词，确认后开始抓取：

```powershell
.\venv\Scripts\python.exe run_xhs.py
```

或（若用 uv）：`uv run run_xhs.py`

### 方式二：直接命令行运行

**若用 uv：**

```powershell
uv run main.py --platform xhs --lt qrcode --type search --keywords "Blender教程,3D建模"
```

**若用 venv：**

```powershell
.\venv\Scripts\activate
python main.py --platform xhs --lt qrcode --type search --keywords "Blender教程,3D建模"
```

- 首次运行会弹出浏览器并提示扫码，登录成功后会自动保存登录态，后续可复用。
- 若扫码一直失败，可在 `base_config.py` 中把 `HEADLESS = False`，便于在浏览器里手动完成滑块等验证。

---

## 5. 结果位置

- 运行结束后，数据在项目的 **`data/`** 目录下，**按日期归档**。
- **原始 CSV**：`data/xhs/csv/YYYY-MM-DD/`（如 `data/xhs/csv/2026-02-21/`）
- **风格精选**：`data/xhs/style_top10/YYYY-MM-DD/`，每个风格（关键词）自动筛选最具代表性的 **10 个帖子**，并下载首图到 `style_XX/images/`，同时生成 `README.md` 汇总。
- 当 `SAVE_DATA_OPTION = "csv"` 时，会得到 **.csv** 文件，通常包含：标题、正文、点赞、收藏、评论、发布时间等字段。

更多存储方式与字段说明见官方：[数据存储指南](https://github.com/NanmiCoder/MediaCrawler/blob/main/docs/data_storage_guide.md)。

---

## 参考

- 仓库：https://github.com/NanmiCoder/MediaCrawler  
- 完整文档与常见问题：https://nanmicoder.github.io/MediaCrawler/  
- 本项目仅供学习研究，请遵守目标平台规则与相关法律法规。
