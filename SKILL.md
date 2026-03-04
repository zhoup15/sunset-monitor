---
name: sunset-monitor
description: 监测指定网页内容变化并自动发送告警邮件；当用户需要定时监控网页、检测关键词或自动触发通知时使用
dependency:
  python:
    - requests>=2.28.0
    - beautifulsoup4>=4.11.0
---

# 网页内容监测 Skill

## 任务目标
- 本 Skill 用于：定时监测网页内容，检测特定关键词并触发告警
- 能力包含：网页抓取、内容解析、关键词检测、邮件通知
- 触发条件：用户需要监控网页变化、自动检测关键词或触发邮件告警

## 前置准备
### 依赖说明
```bash
requests>=2.28.0
beautifulsoup4>=4.11.0
```

### 邮件配置（可选）
如需邮件通知，配置以下环境变量：
```bash
# SMTP服务器信息
export SMTP_HOST="smtp.example.com"
export SMTP_PORT="587"

# 发件人邮箱信息
export SMTP_EMAIL="your_email@example.com"
export SMTP_PASSWORD="your_password_or_app_code"

# 收件人邮箱
export ALERT_EMAIL="recipient@example.com"
```

邮件配置详细说明见 [references/email-config.md](references/email-config.md)

## 操作步骤
### 标准流程
1. **执行监控脚本**
   - 调用 `scripts/monitor.py` 执行网页监测
   - 脚本会自动访问指定URL，提取目标行内容，检测关键词
   - 如果检测到关键词，输出告警信息（已配置邮件则自动发送）

2. **查看结果**
   - 脚本返回详细的监测结果
   - 包含提取的内容、检测结果、告警状态

3. **定时执行配置**（可选）
   - 使用 cron 定时任务实现每天下午4点自动执行
   - 示例 crontab 配置：
     ```bash
     0 16 * * * cd /path/to/project && python /workspace/projects/sunset-monitor/scripts/monitor.py >> monitor.log 2>&1
     ```

### 参数说明
脚本支持以下参数：
- `--url`: 目标网页URL（默认：https://sunsetbot.top/）
- `--target`: 查找的目标词（默认：鲜艳度）
- `--keyword`: 检测的关键词（默认：中烧）

示例：
```bash
# 使用默认参数
python scripts/monitor.py

# 自定义参数
python scripts/monitor.py --url "https://example.com" --target "关键词" --keyword "匹配内容"
```

## 资源索引
- 核心脚本：见 [scripts/monitor.py](scripts/monitor.py)（用途：网页抓取、内容解析、关键词检测、邮件发送）
- 邮件配置：见 [references/email-config.md](references/email-config.md)（何时读取：配置邮件服务时）

## 注意事项
- 邮件功能为可选，未配置环境变量时会跳过邮件发送
- 脚本使用智能匹配方式查找目标行，能适应不同的HTML结构
- 建议在正式使用前手动测试一次，确保配置正确
- 定时执行需要在宿主系统配置 cron 或其他定时工具

## 使用示例
### 示例1：监测日落信息
```bash
python scripts/monitor.py
```
功能：监测 https://sunsetbot.top/ 页面，提取"鲜艳度"相关内容，检测是否包含"中烧"

### 示例2：自定义监测
```bash
python scripts/monitor.py --url "https://weather.com" --target "温度" --keyword "高温"
```
功能：监测天气页面，提取温度信息，检测是否包含"高温"警告

### 示例3：配置定时任务
```bash
# 编辑 crontab
crontab -e

# 添加定时任务（每天下午4点执行）
0 16 * * * cd /path/to/project && python /workspace/projects/sunset-monitor/scripts/monitor.py >> /var/log/sunset-monitor.log 2>&1
```
功能：实现每天自动定时监测
