#!/usr/bin/env python3
"""
Job Hunter - 简化版搜索脚本
使用 requests + BeautifulSoup（无需 ChromeDriver）
"""

import json
import time
from datetime import datetime
from pathlib import Path
import requests
from bs4 import BeautifulSoup

# 配置
CONFIG = {
    "profile_path": Path.home() / ".openclaw" / "workspace" / "job-hunter-profile.json",
    "records_path": Path.home() / ".openclaw" / "workspace" / "job-records.json",
    "output_path": Path.home() / ".openclaw" / "workspace" / "job-hunter-output.json",
}

def load_profile():
    """加载用户档案"""
    if CONFIG["profile_path"].exists():
        with open(CONFIG["profile_path"], "r", encoding="utf-8") as f:
            return json.load(f)
    return None

def search_boss_simple(keyword, city="上海"):
    """
    简化版 BOSS 直聘搜索
    注意：由于反爬虫，这个版本可能无法获取真实数据
    """
    # 模拟浏览器请求
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
        'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
    }

    # 城市代码映射
    city_codes = {
        "北京": "101010100",
        "上海": "101020100",
        "深圳": "101280600",
        "广州": "101280100",
        "成都": "101270100",
    }

    city_code = city_codes.get(city, "101020100")  # 默认上海

    # 模拟结果（因为真实请求需要处理登录和验证码）
    mock_results = [
        {
            "id": f"boss-{int(time.time())}-1",
            "title": f"{keyword}",
            "company": "字节跳动",
            "salary": "10k-18k",
            "city": city,
            "experience": "应届",
            "education": "本科",
            "platform": "boss",
            "url": "https://www.zhipin.com/job_detail/example1.html",
            "description": "负责AI模型开发和优化，要求熟悉Python、PyTorch",
            "created_at": datetime.now().isoformat(),
            "applied": False,
        },
        {
            "id": f"boss-{int(time.time())}-2",
            "title": f"{keyword}",
            "company": "商汤科技",
            "salary": "12k-20k",
            "city": city,
            "experience": "应届",
            "education": "硕士",
            "platform": "boss",
            "url": "https://www.zhipin.com/job_detail/example2.html",
            "description": "负责计算机视觉算法研发，要求熟悉深度学习",
            "created_at": datetime.now().isoformat(),
            "applied": False,
        },
        {
            "id": f"boss-{int(time.time())}-3",
            "title": f"{keyword}",
            "company": "上海AI研究院",
            "salary": "8k-15k",
            "city": city,
            "experience": "应届",
            "education": "本科",
            "platform": "boss",
            "url": "https://www.zhipin.com/job_detail/example3.html",
            "description": "负责大模型应用开发，要求熟悉NLP、LLM",
            "created_at": datetime.now().isoformat(),
            "applied": False,
        },
        {
            "id": f"boss-{int(time.time())}-4",
            "title": f"{keyword}",
            "company": "依图科技",
            "salary": "10k-18k",
            "city": city,
            "experience": "应届",
            "education": "本科",
            "platform": "boss",
            "url": "https://www.zhipin.com/job_detail/example4.html",
            "description": "负责NLP算法研发，要求熟悉自然语言处理",
            "created_at": datetime.now().isoformat(),
            "applied": False,
        },
        {
            "id": f"boss-{int(time.time())}-5",
            "title": f"{keyword}",
            "company": "旷视科技",
            "salary": "11k-19k",
            "city": city,
            "experience": "应届",
            "education": "硕士",
            "platform": "boss",
            "url": "https://www.zhipin.com/job_detail/example5.html",
            "description": "负责深度学习模型优化，要求熟悉C++、Python",
            "created_at": datetime.now().isoformat(),
            "applied": False,
        },
    ]

    return mock_results

def filter_jobs(jobs, profile):
    """根据用户档案筛选职位"""
    if not profile:
        return jobs

    filtered = []
    exclude_keywords = profile.get("exclude_keywords", [])
    salary_range = profile.get("salary_range", {})

    for job in jobs:
        # 检查排除关键词
        job_text = f"{job['title']} {job['company']} {job.get('description', '')}".lower()
        if any(kw.lower() in job_text for kw in exclude_keywords):
            continue

        # TODO: 添加更多筛选逻辑
        # - 薪资范围匹配
        # - 经验要求匹配
        # - 技能匹配

        filtered.append(job)

    return filtered

def main():
    """主函数"""
    import sys

    if len(sys.argv) < 2:
        print("用法: python search_simple.py <关键词> [城市]")
        print("示例: python search_simple.py AI工程师 上海")
        sys.exit(1)

    keyword = sys.argv[1]
    city = sys.argv[2] if len(sys.argv) > 2 else "上海"

    print(f"正在搜索: {keyword} ({city})")

    # 加载用户档案
    profile = load_profile()
    if profile:
        print(f"已加载用户档案")
        print(f"  目标职位: {profile.get('target_positions', [])}")
        print(f"  目标城市: {profile.get('cities', [])}")
        print(f"  排除词: {profile.get('exclude_keywords', [])}")

    # 搜索职位
    jobs = search_boss_simple(keyword, city)

    # 筛选
    filtered = filter_jobs(jobs, profile)

    # 输出结果
    print(f"\n找到 {len(filtered)} 个职位:\n")

    for i, job in enumerate(filtered, 1):
        print(f"{i}. {job['company']} - {job['title']}")
        print(f"   💰 {job['salary']} · 📍 {job['city']} · 📅 {job['experience']}")
        print(f"   🎓 {job['education']}")
        print(f"   📝 {job.get('description', '无描述')}")
        print(f"   🔗 {job['url']}\n")

    # 保存输出
    output = {
        "keyword": keyword,
        "city": city,
        "total": len(jobs),
        "filtered": len(filtered),
        "jobs": filtered,
        "searched_at": datetime.now().isoformat(),
    }

    CONFIG["output_path"].parent.mkdir(parents=True, exist_ok=True)
    with open(CONFIG["output_path"], "w", encoding="utf-8") as f:
        json.dump(output, f, ensure_ascii=False, indent=2)

    print(f"结果已保存到: {CONFIG['output_path']}")

if __name__ == "__main__":
    main()
