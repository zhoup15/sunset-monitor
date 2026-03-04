# 邮件服务配置指南

## 目录
- [概述](#概述)
- [常用邮箱配置](#常用邮箱配置)
- [环境变量说明](#环境变量说明)
- [配置步骤](#配置步骤)
- [测试邮件发送](#测试邮件发送)
- [常见问题](#常见问题)

## 概览
本文档详细说明如何配置邮件服务，使网页监测脚本能够在检测到关键词时自动发送告警邮件。

## 常用邮箱配置

### Gmail
```bash
SMTP_HOST="smtp.gmail.com"
SMTP_PORT="587"
SMTP_EMAIL="your_email@gmail.com"
SMTP_PASSWORD="app_password"  # 需要使用应用专用密码
```

### QQ邮箱
```bash
SMTP_HOST="smtp.qq.com"
SMTP_PORT="587"
SMTP_EMAIL="your_email@qq.com"
SMTP_PASSWORD="authorization_code"  # 需要在QQ邮箱设置中开启SMTP并获取授权码
```

### 163邮箱
```bash
SMTP_HOST="smtp.163.com"
SMTP_PORT="465"
SMTP_EMAIL="your_email@163.com"
SMTP_PASSWORD="authorization_code"  # 需要在163邮箱设置中开启SMTP并获取授权码
```

### Outlook
```bash
SMTP_HOST="smtp-mail.outlook.com"
SMTP_PORT="587"
SMTP_EMAIL="your_email@outlook.com"
SMTP_PASSWORD="your_password"
```

## 环境变量说明

| 环境变量 | 说明 | 示例 | 必需 |
|---------|------|------|------|
| SMTP_HOST | SMTP服务器地址 | smtp.gmail.com | 是 |
| SMTP_PORT | SMTP服务器端口 | 587 | 是 |
| SMTP_EMAIL | 发件人邮箱地址 | your_email@gmail.com | 是 |
| SMTP_PASSWORD | 邮箱密码或授权码 | app_password | 是 |
| ALERT_EMAIL | 收件人邮箱地址 | recipient@example.com | 是 |

## 配置步骤

### 步骤1：获取邮箱授权信息

#### Gmail
1. 登录 Google 账户
2. 进入"安全性"设置
3. 启用"两步验证"
4. 生成"应用专用密码"
5. 使用生成的16位密码作为 SMTP_PASSWORD

#### QQ邮箱
1. 登录 QQ邮箱
2. 进入"设置" -> "账户"
3. 开启"POP3/SMTP服务"
4. 生成授权码
5. 使用授权码作为 SMTP_PASSWORD

#### 163邮箱
1. 登录 163邮箱
2. 进入"设置" -> "POP3/SMTP/IMAP"
3. 开启"SMTP服务"
4. 获取授权码
5. 使用授权码作为 SMTP_PASSWORD

### 步骤2：设置环境变量

#### Linux/Mac (临时配置)
```bash
export SMTP_HOST="smtp.gmail.com"
export SMTP_PORT="587"
export SMTP_EMAIL="your_email@gmail.com"
export SMTP_PASSWORD="your_app_password"
export ALERT_EMAIL="recipient@example.com"
```

#### Linux/Mac (永久配置)
编辑 `~/.bashrc` 或 `~/.zshrc` 文件，添加：
```bash
export SMTP_HOST="smtp.gmail.com"
export SMTP_PORT="587"
export SMTP_EMAIL="your_email@gmail.com"
export SMTP_PASSWORD="your_app_password"
export ALERT_EMAIL="recipient@example.com"
```

然后执行：
```bash
source ~/.bashrc
```

#### Windows (临时配置)
```cmd
set SMTP_HOST=smtp.gmail.com
set SMTP_PORT=587
set SMTP_EMAIL=your_email@gmail.com
set SMTP_PASSWORD=your_app_password
set ALERT_EMAIL=recipient@example.com
```

#### Windows (永久配置)
在系统环境变量中添加上述变量。

### 步骤3：验证配置
检查环境变量是否设置成功：
```bash
echo $SMTP_HOST
echo $SMTP_PORT
echo $SMTP_EMAIL
echo $ALERT_EMAIL
```

## 测试邮件发送

### 方法1：手动执行脚本测试
```bash
cd /workspace/projects/sunset-monitor
python scripts/monitor.py --url "https://example.com" --target "测试" --keyword "测试"
```

### 方法2：使用真实场景测试
```bash
# 使用默认配置测试
python scripts/monitor.py
```

## 常见问题

### Q1：邮件发送失败，提示"认证失败"
**原因**：邮箱密码或授权码不正确  
**解决**：检查 SMTP_PASSWORD 是否正确，Gmail 需要使用应用专用密码

### Q2：无法连接到SMTP服务器
**原因**：SMTP服务器地址或端口配置错误  
**解决**：检查 SMTP_HOST 和 SMTP_PORT 是否正确，参考上面的配置示例

### Q3：未收到邮件但脚本显示发送成功
**原因**：邮件可能被收件人的垃圾邮件过滤器拦截  
**解决**：检查垃圾邮件文件夹，或将发件人邮箱添加到白名单

### Q4：QQ邮箱报错"535 Login fail"
**原因**：未开启SMTP服务或授权码错误  
**解决**：登录QQ邮箱设置中开启SMTP服务，并重新获取授权码

### Q5：如何同时发送给多个收件人
**解决**：当前版本仅支持单个收件人。如需发送给多个收件人，可以：
- 修改脚本支持逗号分隔的多个邮箱
- 或在脚本中循环发送

## 安全建议

1. **不要使用邮箱登录密码**：使用授权码或应用专用密码
2. **保护配置文件**：确保环境变量文件权限正确（600）
3. **定期更换授权码**：提高安全性
4. **使用专用邮箱**：建议为脚本创建专用的发件邮箱

## 示例配置文件

如果不想使用环境变量，可以创建配置文件（需要修改脚本以支持）：

**config.ini**:
```ini
[email]
smtp_host = smtp.gmail.com
smtp_port = 587
smtp_email = your_email@gmail.com
smtp_password = your_app_password
alert_email = recipient@example.com
```
