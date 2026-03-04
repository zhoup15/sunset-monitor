# 网页内容监测工具 (Sunset Monitor)

一个功能强大的网页内容监测工具，用于定时检测网页变化并发送告警邮件。

## 功能特性

- 🕸️ **网页内容抓取**：自动访问指定URL并提取目标内容
- 🔍 **关键词检测**：智能检测指定关键词的出现
- 📧 **邮件通知**：检测到关键词时自动发送告警邮件
- ⚙️ **灵活配置**：支持自定义URL、目标词和关键词
- 📊 **网页界面**：提供直观的配置和监测结果展示
- 📅 **定时执行**：支持通过cron等工具实现定时监测

## 快速开始

### 环境要求

- Python 3.7+
- 依赖包：`requests`, `beautifulsoup4`

### 安装步骤

1. **克隆仓库**

```bash
git clone https://github.com/your-username/sunset-monitor.git
cd sunset-monitor
```

2. **安装依赖**

```bash
pip install -r requirements.txt
```

3. **配置环境变量** (可选，用于邮件通知)

```bash
# Linux/Mac
export SMTP_HOST="smtp.example.com"
export SMTP_PORT="587"
export SMTP_EMAIL="your_email@example.com"
export SMTP_PASSWORD="your_password_or_app_code"
export ALERT_EMAIL="recipient@example.com"

# Windows
set SMTP_HOST=smtp.example.com
set SMTP_PORT=587
set SMTP_EMAIL=your_email@example.com
set SMTP_PASSWORD=your_password_or_app_code
set ALERT_EMAIL=recipient@example.com
```

### 基本使用

#### 命令行方式

```bash
# 使用默认参数（监测日落信息）
python scripts/monitor.py

# 自定义参数
python scripts/monitor.py --url "https://example.com" --target "关键词" --keyword "匹配内容"
```

#### 网页界面方式

1. 启动网页服务

```bash
python web/app.py
```

2. 访问 `http://localhost:8000` 配置监测任务

## 配置说明

### 命令行参数

- `--url`：目标网页URL（默认：https://sunsetbot.top/）
- `--target`：查找的目标词（默认：鲜艳度）
- `--keyword`：检测的关键词（默认：中烧）

### 邮件配置

支持多种邮箱服务的SMTP配置：

- **Gmail**：需要使用应用专用密码
- **QQ邮箱**：需要开启SMTP服务并获取授权码
- **163邮箱**：需要开启SMTP服务并获取授权码
- **Outlook**：直接使用邮箱密码

详细配置指南见 [references/email-config.md](references/email-config.md)

### 配置文件

除了环境变量，还支持使用配置文件 `config.ini`：

```ini
[email]
smtp_host = smtp.gmail.com
smtp_port = 587
smtp_email = your_email@gmail.com
smtp_password = your_app_password
alert_email = recipient@example.com

[monitor]
default_url = https://sunsetbot.top/
default_target = 鲜艳度
default_keyword = 中烧
```

## 定时执行

### Linux/Mac (使用cron)

```bash
# 编辑crontab
crontab -e

# 添加定时任务（每天下午4点执行）
0 16 * * * cd /path/to/project && python scripts/monitor.py >> monitor.log 2>&1
```

### Windows (使用任务计划程序)

1. 打开「任务计划程序」
2. 创建新任务
3. 设置触发条件（如每天下午4点）
4. 添加操作：运行 `python scripts/monitor.py`

### GitHub Actions (推荐)

在GitHub仓库中设置定时执行任务：

1. 创建 `.github/workflows/monitor.yml` 文件：

```yaml
name: Webpage Monitor

on:
  schedule:
    - cron: '0 16 * * *'  # 每天下午4点执行
  workflow_dispatch:  # 手动触发

jobs:
  monitor:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      
      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.10'
      
      - name: Install dependencies
        run: |
          python -m pip install --upgrade pip
          pip install -r requirements.txt
      
      - name: Run monitor
        run: python scripts/monitor.py
        env:
          SMTP_HOST: ${{ secrets.SMTP_HOST }}
          SMTP_PORT: ${{ secrets.SMTP_PORT }}
          SMTP_EMAIL: ${{ secrets.SMTP_EMAIL }}
          SMTP_PASSWORD: ${{ secrets.SMTP_PASSWORD }}
          ALERT_EMAIL: ${{ secrets.ALERT_EMAIL }}
```

2. 在GitHub仓库中设置环境变量：
   - 进入仓库 → Settings → Secrets and variables → Actions
   - 添加以下 secrets：
     - `MONITOR_URL`: 目标网页URL（可选，默认：https://sunsetbot.top/）
     - `MONITOR_TARGET`: 查找的目标词（可选，默认：鲜艳度）
     - `MONITOR_KEYWORD`: 检测的关键词（可选，默认：中烧）
     - `SMTP_HOST`: SMTP服务器地址
     - `SMTP_PORT`: SMTP服务器端口
     - `SMTP_EMAIL`: 发件人邮箱
     - `SMTP_PASSWORD`: 邮箱密码或授权码
     - `ALERT_EMAIL`: 收件人邮箱

## 项目结构

```
sunset-monitor/
├── scripts/           # 核心脚本
│   └── monitor.py     # 监测主脚本
├── web/               # 网页界面
│   ├── app.py         # 网页应用
│   └── templates/     # HTML模板
├── references/        # 参考文档
│   └── email-config.md # 邮件配置指南
├── requirements.txt   # 依赖包
├── README.md          # 项目说明
└── .gitignore         # Git忽略文件
```

## 常见问题

### Q: 邮件发送失败怎么办？

A: 请检查：
1. SMTP服务器地址和端口是否正确
2. 邮箱密码或授权码是否正确
3. 邮箱是否开启了SMTP服务
4. 网络连接是否正常

### Q: 如何监测多个网页？

A: 可以创建多个配置文件，或使用不同的命令行参数执行多次。

### Q: 如何提高监测的准确性？

A: 选择更具体的目标词和关键词，确保它们在网页中唯一且稳定出现。

## 贡献

欢迎提交Issue和Pull Request！

## 注意事项

- **邮件功能**：为可选功能，未配置时会跳过邮件发送
- **智能匹配**：脚本使用智能匹配方式查找目标行，能适应不同的HTML结构
- **测试建议**：建议在正式使用前手动测试一次，确保配置正确
- **定时执行**：需要在宿主系统配置cron或其他定时工具
- **安全存储**：配置文件中的密码信息请妥善保管
- **反爬虫设计**：脚本已添加反爬虫措施，包括：
  - 随机User-Agent
  - 完整的HTTP请求头
  - 1-3秒的随机延迟
  - 模拟人类访问行为
- **GitHub Actions注意事项**：
  - 由于GitHub Actions的IP地址可能被目标网站识别，建议适当调整执行频率
  - 如遇到访问限制，可以考虑使用代理服务
  - 监控执行日志，及时发现和解决访问问题

## 许可证

MIT License