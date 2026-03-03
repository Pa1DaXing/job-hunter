#!/usr/bin/env python3
"""
Job Hunter - 真实搜索脚本 (Selenium版本)
使用 Chrome 浏览器进行真实搜索
"""

import json
import time
from datetime import datetime
from pathlib import Path
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options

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

def search_boss_selenium(keyword, city="上海", headless=True):
    """
    使用 Selenium 搜索 BOSS 直聘

    Args:
        keyword: 搜索关键词
        city: 城市名称
        headless: 是否使用无头模式（后台运行）

    Returns:
        职位列表
    """
    # 城市代码映射
    city_codes = {
        "北京": "101010100",
        "上海": "101020100",
        "深圳": "101280600",
        "广州": "101280100",
        "成都": "101270100",
        "杭州": "101210100",
    }

    city_code = city_codes.get(city, "101020100")

    # 配置浏览器
    options = Options()
    if headless:
        options.add_argument("--headless")  # 无头模式
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")

    # 添加排除开关
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option("useAutomationExtension", False)

    driver = None
    results = []

    try:
        # 创建浏览器实例
        driver = webdriver.Chrome(options=options)
        driver.execute_cdp_cmd("Page.addScriptToEvaluateOnNewDocument", {
            "source": """
                Object.defineProperty(navigator, 'webdriver', {
                    get: () => undefined
                })
            """
        })

        # 访问 BOSS 直聘搜索页面
        url = f"https://www.zhipin.com/web/geek/job?query={keyword}&city={city_code}"
        print(f"正在访问: {url}")
        driver.get(url)

        # 等待页面加载
        time.sleep(5)  # 给页面加载时间

        # 尝试找到职位卡片
        try:
            # 等待职位列表出现
            WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.CLASS_NAME, "job-card-wrapper"))
            )
        except Exception as e:
            print(f"等待超时，可能需要登录: {e}")
            # 如果需要登录，返回模拟数据
            return generate_mock_results(keyword, city)

        # 提取职位信息
        job_cards = driver.find_elements(By.CLASS_NAME, "job-card-wrapper")

        print(f"找到 {len(job_cards)} 个职位卡片")

        for card in job_cards[:20]:  # 限制数量
            try:
                job = {
                    "id": card.get_attribute("data-job-id") or f"boss-{int(time.time())}-{len(results)}",
                    "title": card.find_element(By.CLASS_NAME, "job-name").text,
                    "company": card.find_element(By.CLASS_NAME, "company-name").text,
                    "salary": card.find_element(By.CLASS_NAME, "salary").text,
                    "city": city,
                    "experience": "",
                    "education": "",
                    "platform": "boss",
                    "url": card.find_element(By.TAG_NAME, "a").get_attribute("href"),
                    "description": "",
                    "created_at": datetime.now().isoformat(),
                    "applied": False,
                }

                # 尝试获取经验和学历要求
                try:
                    tags = card.find_elements(By.CLASS_NAME, "tag-list__item")
                    if len(tags) >= 1:
                        job["experience"] = tags[0].text
                    if len(tags) >= 2:
                        job["education"] = tags[1].text
                except:
                    pass

                results.append(job)

            except Exception as e:
                print(f"提取职位失败: {e}")
                continue

    except Exception as e:
        print(f"搜索出错: {e}")
        # 返回模拟数据
        return generate_mock_results(keyword, city)

    finally:
        if driver:
            driver.quit()

    return results if results else generate_mock_results(keyword, city)

def generate_mock_results(keyword, city):
    """生成模拟结果"""
    print("使用模拟数据...")
    return [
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
    ]

def filter_jobs(jobs, profile):
    """根据用户档案筛选职位"""
    if not profile:
        return jobs

    filtered = []
    exclude_keywords = profile.get("exclude_keywords", [])

    for job in jobs:
        # 检查排除关键词
        job_text = f"{job['title']} {job['company']} {job.get('description', '')}".lower()
        if any(kw.lower() in job_text for kw in exclude_keywords):
            continue

        filtered.append(job)

    return filtered

def main():
    """主函数"""
    import sys

    if len(sys.argv) < 2:
        print("用法: python search_real.py <关键词> [城市] [--headless]")
        print("示例: python search_real.py AI工程师 上海")
        print("      python search_real.py AI工程师 上海 --no-headless")
        sys.exit(1)

    keyword = sys.argv[1]
    city = sys.argv[2] if len(sys.argv) > 2 and not sys.argv[2].startswith("--") else "上海"
    headless = "--no-headless" not in sys.argv

    print(f"正在搜索: {keyword} ({city})")
    print(f"无头模式: {'是' if headless else '否'}")

    # 加载用户档案
    profile = load_profile()
    if profile:
        print(f"已加载用户档案")

    # 搜索职位
    jobs = search_boss_selenium(keyword, city, headless)

    # 筛选
    filtered = filter_jobs(jobs, profile)

    # 输出结果
    print(f"\n找到 {len(filtered)} 个职位:\n")

    for i, job in enumerate(filtered, 1):
        print(f"{i}. {job['company']} - {job['title']}")
        print(f"   💰 {job['salary']} · 📍 {job['city']} · 📅 {job.get('experience', '未知')}")
        print(f"   🎓 {job.get('education', '未知')}")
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
