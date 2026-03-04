#!/usr/bin/env python3
"""
网页内容监测脚本
监测指定网页内容，提取目标行，检测关键词并发送告警邮件
"""

import os
import sys
import argparse
import smtplib
import re
import configparser
import time
import random
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.header import Header
import requests
from bs4 import BeautifulSoup


def load_config():
    """
    加载配置文件
    
    返回:
        dict: 配置信息
    """
    config = {}
    config_file = 'config.ini'
    
    if os.path.exists(config_file):
        parser = configparser.ConfigParser()
        parser.read(config_file)
        
        if 'email' in parser:
            config['smtp_host'] = parser.get('email', 'smtp_host', fallback=None)
            config['smtp_port'] = parser.get('email', 'smtp_port', fallback='587')
            config['smtp_email'] = parser.get('email', 'smtp_email', fallback=None)
            config['smtp_password'] = parser.get('email', 'smtp_password', fallback=None)
            config['alert_email'] = parser.get('email', 'alert_email', fallback=None)
        
        if 'monitor' in parser:
            config['default_url'] = parser.get('monitor', 'default_url', fallback='https://sunsetbot.top/')
            config['default_target'] = parser.get('monitor', 'default_target', fallback='鲜艳度')
            config['default_keyword'] = parser.get('monitor', 'default_keyword', fallback='中烧')
    
    return config


def monitor_webpage(url, target, keyword):
    """
    监测网页内容
    
    参数:
        url: 目标网页URL
        target: 查找的目标词
        keyword: 检测的关键词
    
    返回:
        dict: 包含监测结果的字典
    """
    result = {
        'url': url,
        'target': target,
        'keyword': keyword,
        'success': False,
        'found_target': False,
        'found_keyword': False,
        'target_content': None,
        'error': None,
        'email_sent': False
    }
    
    try:
        # 反爬虫设置
        # 1. 随机User-Agent
        user_agents = [
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
            "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/14.1.1 Safari/605.1.15",
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:89.0) Gecko/20100101 Firefox/89.0",
            "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
            "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
        ]
        
        # 2. 构建请求头
        headers = {
            "User-Agent": random.choice(user_agents),
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
            "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8",
            "Accept-Encoding": "gzip, deflate, br",
            "Connection": "keep-alive",
            "Upgrade-Insecure-Requests": "1",
            "Cache-Control": "max-age=0"
        }
        
        # 3. 随机延迟，模拟人类行为
        delay = random.uniform(1, 3)
        print(f"等待 {delay:.2f} 秒后访问网页...")
        time.sleep(delay)
        
        # 4. 抓取网页内容
        print(f"正在访问网页: {url}")
        response = requests.get(url, headers=headers, timeout=30)
        response.raise_for_status()
        
        # 2. 解析HTML
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # 3. 查找目标行（使用模糊匹配）
        target_content = find_target_content(soup, target)
        
        if target_content:
            result['found_target'] = True
            result['target_content'] = target_content
            print(f"找到 '{target}' 相关内容:\n{target_content}")
            
            # 4. 检测关键词
            if keyword in target_content:
                result['found_keyword'] = True
                result['success'] = True
                print(f"\n检测到关键词 '{keyword}'，触发告警！")
                print("=" * 50)
                print("告警信息:")
                print(f"网页: {url}")
                print(f"内容: {target_content}")
                print("=" * 50)
                
                # 5. 发送邮件（如果配置了）
                email_sent = send_email_alert(
                    url=url,
                    target=target,
                    content=target_content,
                    keyword=keyword
                )
                result['email_sent'] = email_sent
            else:
                result['success'] = True
                print(f"\n未检测到关键词 '{keyword}'")
        else:
            result['success'] = True
            print(f"未找到 '{target}' 相关内容")
    
    except requests.exceptions.RequestException as e:
        error_msg = f"网络请求失败: {str(e)}"
        result['error'] = error_msg
        print(f"错误: {error_msg}", file=sys.stderr)
        # 发送错误邮件
        send_email_alert(
            url=url,
            target=target,
            content="",
            error=error_msg
        )
    except Exception as e:
        error_msg = f"监测过程中发生错误: {str(e)}"
        result['error'] = error_msg
        print(f"错误: {error_msg}", file=sys.stderr)
        # 发送错误邮件
        send_email_alert(
            url=url,
            target=target,
            content="",
            error=error_msg
        )
    
    return result


def find_target_content(soup, target):
    """
    在HTML中查找包含目标词的内容
    
    参数:
        soup: BeautifulSoup对象
        target: 目标词
    
    返回:
        str: 找到的内容，未找到返回None
    """
    # 策略1: 在纯文本中查找
    page_text = soup.get_text()
    lines = page_text.split('\n')
    
    for i, line in enumerate(lines):
        line_stripped = line.strip()
        if not line_stripped:
            continue
        
        # 精确匹配目标词
        if target in line_stripped:
            # 返回整行内容
            return line_stripped
    
    # 策略2: 查找包含目标词的文本块（考虑换行）
    target_pattern = re.escape(target)
    pattern = rf'.*{target_pattern}.*'
    
    match = re.search(pattern, page_text, re.MULTILINE)
    if match:
        matched_text = match.group(0).strip()
        # 提取第一行
        first_line = matched_text.split('\n')[0].strip()
        if first_line:
            return first_line
    
    # 策略3: 在所有文本节点中查找（处理特殊HTML结构）
    for element in soup.find_all(text=True):
        text = element.strip()
        if text and target in text:
            return text
    
    return None


def send_email_alert(url, target, content, keyword=None, error=None):
    """
    发送告警邮件
    
    参数:
        url: 网页URL
        target: 目标词
        content: 提取的内容
        keyword: 检测到的关键词
        error: 错误信息
    """
    # 读取环境变量
    smtp_host = os.getenv('SMTP_HOST')
    smtp_port = os.getenv('SMTP_PORT', '587')
    smtp_email = os.getenv('SMTP_EMAIL')
    smtp_password = os.getenv('SMTP_PASSWORD')
    alert_email = os.getenv('ALERT_EMAIL')
    
    # 检查是否配置了邮件
    if not all([smtp_host, smtp_email, smtp_password, alert_email]):
        print("\n提示: 未配置邮件服务，跳过邮件发送")
        print("如需邮件通知，请配置环境变量：SMTP_HOST, SMTP_PORT, SMTP_EMAIL, SMTP_PASSWORD, ALERT_EMAIL")
        return False
    
    try:
        print("\n正在发送告警邮件...")
        
        # 创建邮件
        msg = MIMEMultipart()
        msg['From'] = Header(f"网页监测 <{smtp_email}>")
        msg['To'] = Header(alert_email)
        
        # 根据是否有错误信息设置邮件主题
        if error:
            msg['Subject'] = Header("【错误】网页监测失败", 'utf-8')
        else:
            msg['Subject'] = Header(f"【告警】检测到关键词 '{keyword}'", 'utf-8')
        
        # 邮件正文
        import datetime
        if error:
            email_body = f"""
网页内容监测错误
================================

监测时间: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

监测网页: {url}
目标内容: {target}

错误信息:
{error}

================================
此邮件由网页监测脚本自动发送
"""
        else:
            email_body = f"""
网页内容监测告警
================================

监测时间: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

告警网页: {url}
目标内容: {target}
检测关键词: {keyword}

提取内容:
{content}

================================
此邮件由网页监测脚本自动发送
"""
        
        msg.attach(MIMEText(email_body, 'plain', 'utf-8'))
        
        # 发送邮件
        server = smtplib.SMTP(smtp_host, int(smtp_port))
        server.starttls()
        server.login(smtp_email, smtp_password)
        server.sendmail(smtp_email, [alert_email], msg.as_string())
        server.quit()
        
        print(f"邮件已成功发送至: {alert_email}")
        return True
    
    except Exception as e:
        print(f"邮件发送失败: {str(e)}", file=sys.stderr)
        return False


def main():
    """主函数"""
    # 加载配置文件
    config = load_config()
    
    # 从环境变量读取默认值，优先级：环境变量 > 配置文件 > 硬编码默认值
    default_url = os.getenv('MONITOR_URL', config.get('default_url', 'https://sunsetbot.top/'))
    default_target = os.getenv('MONITOR_TARGET', config.get('default_target', '鲜艳度'))
    default_keyword = os.getenv('MONITOR_KEYWORD', config.get('default_keyword', '中烧'))
    
    parser = argparse.ArgumentParser(description='网页内容监测工具')
    parser.add_argument('--url', 
                        default=default_url,
                        help='目标网页URL')
    parser.add_argument('--target', 
                        default=default_target,
                        help='查找的目标词')
    parser.add_argument('--keyword', 
                        default=default_keyword,
                        help='检测的关键词')
    
    args = parser.parse_args()
    
    # 执行监测
    result = monitor_webpage(args.url, args.target, args.keyword)
    
    # 退出码
    if result['error']:
        sys.exit(1)
    elif result['found_keyword']:
        sys.exit(0)  # 检测到关键词，正常退出
    else:
        sys.exit(0)


if __name__ == '__main__':
    main()
