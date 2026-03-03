#!/usr/bin/env python3
"""
Job Hunter - BOSS直聘搜索脚本
搜索指定职位并返回结果列表
"""

import json
import time
from datetime import datetime
from pathlib import Path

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

def save_profile(profile):
    """保存用户档案"""
    CONFIG["profile_path"].parent.mkdir(parents=True, exist_ok=True)
    with open(CONFIG["profile_path"], "w", encoding="utf-8") as f:
        json.dump(profile, f, ensure_ascii=False, indent=2)

def load_records():
    """加载职位记录"""
    if CONFIG["records_path"].exists():
        with open(CONFIG["records_path"], "r", encoding="utf-8") as f:
            return json.load(f)
    return {"jobs": []}

def save_records(records):
    """保存职位记录"""
    CONFIG["records_path"].parent.mkdir(parents=True, exist_ok=True)
    with open(CONFIG["records_path"], "w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False, indent=2)

def search_boss(keyword, city="北京", page=1):
    """
    搜索BOSS直聘职位

    注意：这是模拟示例
    实际使用需要：
    1. 使用 Selenium 或 Puppeteer
    2. 处理登录和验证码
    3. 遵守平台规则
    """
    # 模拟搜索结果
    mock_results = [
        {
            "id": f"boss-{int(time.time())}-{i}",
            "title": keyword,
            "company": f"示例公司{i}",
            "salary": f"{15+i*5}k-{25+i*5}k",
            "city": city,
            "experience": "1-3年",
            "education": "本科",
            "platform": "boss",
            "url": f"https://www.zhipin.com/job_detail/{i}.html",
            "created_at": datetime.now().isoformat(),
            "applied": False,
        }
        for i in range(1, 6)
    ]

    return mock_results

def search_jobs(keyword, city=None):
    """搜索职位（多平台）"""
    profile = load_profile()

    # 使用用户档案中的城市，如果没有指定
    if city is None and profile:
        city = profile.get("cities", ["北京"])[0]
    elif city is None:
        city = "北京"

    # 搜索各平台
    results = []

    # BOSS直聘
    boss_results = search_boss(keyword, city)
    results.extend(boss_results)

    # TODO: 添加其他平台搜索
    # liepin_results = search_liepin(keyword, city)
    # results.extend(liepin_results)

    # 保存到记录
    records = load_records()
    existing_ids = {job["id"] for job in records["jobs"]}

    for job in results:
        if job["id"] not in existing_ids:
            records["jobs"].append(job)

    save_records(records)

    return results

def filter_jobs(jobs, profile):
    """根据用户档案筛选职位"""
    if not profile:
        return jobs

    filtered = []
    exclude_keywords = profile.get("exclude_keywords", [])

    for job in jobs:
        # 检查排除关键词
        job_text = f"{job['title']} {job['company']}".lower()
        if any(kw in job_text for kw in exclude_keywords):
            continue

        # TODO: 添加更多筛选逻辑
        # - 薪资范围
        # - 经验要求
        # - 技能匹配

        filtered.append(job)

    return filtered

def main():
    """主函数"""
    import sys

    if len(sys.argv) < 2:
        print("用法: python search_boss.py <关键词> [城市]")
        print("示例: python search_boss.py AI工程师 北京")
        sys.exit(1)

    keyword = sys.argv[1]
    city = sys.argv[2] if len(sys.argv) > 2 else None

    print(f"正在搜索: {keyword} ({city or '默认城市'})")

    # 加载用户档案
    profile = load_profile()
    if profile:
        print(f"已加载用户档案: {profile.get('target_positions', [])}")

    # 搜索职位
    jobs = search_jobs(keyword, city)

    # 筛选
    filtered = filter_jobs(jobs, profile)

    # 输出结果
    print(f"\n找到 {len(filtered)} 个职位:\n")

    for i, job in enumerate(filtered, 1):
        print(f"{i}. {job['company']} - {job['title']}")
        print(f"   💰 {job['salary']} · 📍 {job['city']} · 📅 {job['experience']}")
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

    with open(CONFIG["output_path"], "w", encoding="utf-8") as f:
        json.dump(output, f, ensure_ascii=False, indent=2)

    print(f"结果已保存到: {CONFIG['output_path']}")

if __name__ == "__main__":
    main()
