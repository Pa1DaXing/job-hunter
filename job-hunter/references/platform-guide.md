# 求职助手 - 平台搜索指南

## BOSS直聘搜索

### 技术方案

**方案1: Selenium + ChromeDriver**

```python
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

def search_boss_with_selenium(keyword, city="北京"):
    # 配置浏览器
    options = webdriver.ChromeOptions()
    options.add_argument("--headless")  # 无头模式
    options.add_argument("--disable-blink-features=AutomationControlled")

    driver = webdriver.Chrome(options=options)

    try:
        # 访问BOSS直聘
        url = f"https://www.zhipin.com/web/geek/job?query={keyword}&city=101010100"
        driver.get(url)

        # 等待加载
        time.sleep(3)

        # 提取职位列表
        job_cards = driver.find_elements(By.CLASS_NAME, "job-card-wrapper")

        results = []
        for card in job_cards[:20]:  # 限制数量
            try:
                job = {
                    "title": card.find_element(By.CLASS_NAME, "job-name").text,
                    "company": card.find_element(By.CLASS_NAME, "company-name").text,
                    "salary": card.find_element(By.CLASS_NAME, "salary").text,
                    "url": card.find_element(By.TAG_NAME, "a").get_attribute("href"),
                }
                results.append(job)
            except:
                continue

        return results

    finally:
        driver.quit()
```

**方案2: Puppeteer (Node.js)**

```javascript
const puppeteer = require('puppeteer');

async function searchBoss(keyword, city = '北京') {
  const browser = await puppeteer.launch({ headless: true });
  const page = await browser.newPage();

  try {
    // 设置用户代理
    await page.setUserAgent('Mozilla/5.0...');

    // 访问搜索页面
    const url = `https://www.zhipin.com/web/geek/job?query=${encodeURIComponent(keyword)}`;
    await page.goto(url, { waitUntil: 'networkidle2' });

    // 等待职位列表加载
    await page.waitForSelector('.job-card-wrapper', { timeout: 10000 });

    // 提取数据
    const jobs = await page.evaluate(() => {
      const cards = document.querySelectorAll('.job-card-wrapper');
      return Array.from(cards).slice(0, 20).map(card => ({
        title: card.querySelector('.job-name')?.textContent || '',
        company: card.querySelector('.company-name')?.textContent || '',
        salary: card.querySelector('.salary')?.textContent || '',
        url: card.querySelector('a')?.href || '',
      }));
    });

    return jobs;
  } finally {
    await browser.close();
  }
}
```

### 注意事项

1. **反爬虫机制**
   - BOSS直聘有严格的反爬虫措施
   - 需要模拟真实用户行为
   - 使用合理的请求间隔（3-5秒）

2. **登录要求**
   - 搜索需要登录
   - 可能需要验证码
   - 建议使用Cookie保持登录状态

3. **频率限制**
   - 不要频繁请求
   - 建议每天搜索次数不超过10次
   - 使用代理IP池（如果需要）

---

## 猎聘搜索

### API方式（推荐）

猎聘提供部分开放API，可以申请接入：
- https://open.liepin.com/

### Web Scraping

```python
def search_liepin(keyword, city="北京"):
    # 类似BOSS直聘的实现
    # 注意猎聘的反爬虫措施
    pass
```

---

## 拉勾搜索

### 注意事项

拉勾反爬虫非常严格，建议：
1. 使用官方API（如果有）
2. 或手动操作 + 辅助工具
3. 不要频繁爬取

---

## 智联招聘

### API接入

智联提供企业API：
- https://open.zhaopin.com/

### 个人使用

可以使用 Selenium 模拟登录和搜索。

---

## 综合建议

### 最佳实践

1. **优先使用官方API**
   - 合规、稳定
   - 数据质量高
   - 无反爬虫问题

2. **Web Scraping 作为补充**
   - 注意频率控制
   - 模拟真实用户
   - 处理验证码

3. **数据存储**
   - 本地JSON文件（简单）
   - SQLite数据库（中等）
   - MySQL/PostgreSQL（生产）

### 错误处理

```python
import time
import random

def safe_search(search_func, *args, max_retries=3, **kwargs):
    """安全的搜索函数，带重试和延迟"""
    for attempt in range(max_retries):
        try:
            # 随机延迟，模拟真实用户
            time.sleep(random.uniform(2, 5))

            result = search_func(*args, **kwargs)
            return result

        except Exception as e:
            print(f"搜索失败 (尝试 {attempt+1}/{max_retries}): {e}")

            if attempt < max_retries - 1:
                # 指数退避
                wait_time = (2 ** attempt) * 3
                print(f"等待 {wait_time} 秒后重试...")
                time.sleep(wait_time)
            else:
                raise

    return []
```

---

## 法律风险提示

⚠️ **重要**

- Web Scraping 可能违反平台服务条款
- 仅用于个人学习和研究
- 不要用于商业用途
- 遵守 `robots.txt` 规则
- 不要过度请求，影响平台服务

---

## 替代方案

如果不想爬虫，可以考虑：

1. **手动搜索 + 辅助记录**
   - 自己搜索，AI帮你整理和筛选
   - 最安全、最稳定

2. **RSS订阅**
   - 一些平台提供RSS订阅
   - 自动获取更新

3. **第三方聚合服务**
   - 使用现成的职位聚合API
   - 可能需要付费

---

**下一步：实现第一个搜索功能**
