#!/usr/bin/env python3
"""
测试脚本
验证监测功能是否正常
"""

import os
import sys
import tempfile
from scripts.monitor import monitor_webpage, load_config


def test_monitor_basic():
    """测试基本监测功能"""
    print("=== 测试基本监测功能 ===")
    
    # 测试1: 正常监测
    print("测试1: 正常监测")
    result = monitor_webpage(
        url="https://example.com",
        target="Example",
        keyword="domain"
    )
    
    print(f"成功: {result['success']}")
    print(f"找到目标: {result['found_target']}")
    print(f"找到关键词: {result['found_keyword']}")
    print(f"错误: {result['error']}")
    print()
    
    # 测试2: 测试不存在的URL
    print("测试2: 测试不存在的URL")
    result = monitor_webpage(
        url="https://this-url-does-not-exist-123456.com",
        target="Example",
        keyword="domain"
    )
    
    print(f"成功: {result['success']}")
    print(f"错误: {result['error']}")
    print()
    
    # 测试3: 测试找不到目标词
    print("测试3: 测试找不到目标词")
    result = monitor_webpage(
        url="https://example.com",
        target="不存在的目标词",
        keyword="domain"
    )
    
    print(f"成功: {result['success']}")
    print(f"找到目标: {result['found_target']}")
    print()


def test_config_loading():
    """测试配置文件加载"""
    print("=== 测试配置文件加载 ===")
    
    # 创建临时配置文件
    with tempfile.NamedTemporaryFile(mode='w', suffix='.ini', delete=False) as f:
        f.write("""
[email]
smtp_host = smtp.test.com
smtp_port = 587
smtp_email = test@example.com
smtp_password = test_password
alert_email = recipient@example.com

[monitor]
default_url = https://test.com
default_target = 测试目标
default_keyword = 测试关键词
""")
        temp_config = f.name
    
    # 重命名为config.ini
    os.rename(temp_config, 'config.ini')
    
    # 测试加载配置
    config = load_config()
    print(f"加载配置成功: {bool(config)}")
    print(f"SMTP主机: {config.get('smtp_host')}")
    print(f"默认URL: {config.get('default_url')}")
    print(f"默认目标: {config.get('default_target')}")
    print(f"默认关键词: {config.get('default_keyword')}")
    print()
    
    # 清理配置文件
    if os.path.exists('config.ini'):
        os.remove('config.ini')


def test_email_config():
    """测试邮件配置"""
    print("=== 测试邮件配置 ===")
    
    # 保存原始环境变量
    original_env = {}
    for key in ['SMTP_HOST', 'SMTP_PORT', 'SMTP_EMAIL', 'SMTP_PASSWORD', 'ALERT_EMAIL']:
        original_env[key] = os.getenv(key)
    
    # 设置测试环境变量
    os.environ['SMTP_HOST'] = 'smtp.test.com'
    os.environ['SMTP_PORT'] = '587'
    os.environ['SMTP_EMAIL'] = 'test@example.com'
    os.environ['SMTP_PASSWORD'] = 'test_password'
    os.environ['ALERT_EMAIL'] = 'recipient@example.com'
    
    print("邮件配置已设置")
    print(f"SMTP_HOST: {os.getenv('SMTP_HOST')}")
    print(f"SMTP_PORT: {os.getenv('SMTP_PORT')}")
    print(f"SMTP_EMAIL: {os.getenv('SMTP_EMAIL')}")
    print(f"ALERT_EMAIL: {os.getenv('ALERT_EMAIL')}")
    print()
    
    # 恢复原始环境变量
    for key, value in original_env.items():
        if value is None:
            del os.environ[key]
        else:
            os.environ[key] = value
    
    print("邮件配置已恢复")


def main():
    """主测试函数"""
    print("开始测试网页内容监测工具")
    print("=" * 60)
    
    test_monitor_basic()
    test_config_loading()
    test_email_config()
    
    print("=" * 60)
    print("测试完成")


if __name__ == '__main__':
    main()