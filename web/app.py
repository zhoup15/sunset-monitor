#!/usr/bin/env python3
"""
网页界面应用
提供配置和监测结果展示功能
"""

import os
import sys
import uvicorn
from fastapi import FastAPI, Request, Form
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles

# 添加父目录到路径，以便导入monitor模块
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scripts.monitor import monitor_webpage

app = FastAPI()

# 配置模板目录
templates = Jinja2Templates(directory="web/templates")

# 配置静态文件目录
app.mount("/static", StaticFiles(directory="web/static"), name="static")


@app.get("/")
async def index(request: Request):
    """首页"""
    return templates.TemplateResponse("index.html", {
        "request": request,
        "smtp_host": os.getenv("SMTP_HOST", ""),
        "smtp_port": os.getenv("SMTP_PORT", "587"),
        "smtp_email": os.getenv("SMTP_EMAIL", ""),
        "alert_email": os.getenv("ALERT_EMAIL", ""),
    })


@app.post("/monitor")
async def monitor(
    request: Request,
    url: str = Form("https://sunsetbot.top/"),
    target: str = Form("鲜艳度"),
    keyword: str = Form("中烧"),
):
    """执行监测任务"""
    # 直接使用环境变量中的配置
    # 执行监测
    result = monitor_webpage(url, target, keyword)
    
    return templates.TemplateResponse("result.html", {
        "request": request,
        "result": result,
        "url": url,
        "target": target,
        "keyword": keyword,
    })


@app.get("/config")
async def config(request: Request):
    """配置页面"""
    return templates.TemplateResponse("config.html", {
        "request": request,
        "smtp_host": os.getenv("SMTP_HOST", ""),
        "smtp_port": os.getenv("SMTP_PORT", "587"),
        "smtp_email": os.getenv("SMTP_EMAIL", ""),
        "alert_email": os.getenv("ALERT_EMAIL", ""),
    })


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)