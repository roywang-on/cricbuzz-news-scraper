#!/usr/bin/env python
# coding: utf-8

# In[ ]:


"""
Cricbuzz News Scraper
---------------------
功能：
1. 获取 Cricbuzz 首页 HTML
2. 抓取新闻标题和链接
3. 进入新闻详情页，抓取第一张图片 URL
4. 保存到 CSV 文件 data/cricbuzz_news.csv

Usage:
    python scraper.py
"""

import os
from urllib.parse import urljoin

import pandas as pd
import requests
from bs4 import BeautifulSoup

BASE_URL = "https://www.cricbuzz.com/"
OUTPUT_DIR = "data"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "cricbuzz_news.csv")


def fetch_homepage():
    """
    获取 Cricbuzz 首页 HTML 并返回 BeautifulSoup 对象
    Fetch Cricbuzz homepage and return BeautifulSoup object.
    """
    print("[1/4] Fetching Cricbuzz homepage...")
    response = requests.get(BASE_URL, timeout=10)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")
    return soup


def extract_headlines(soup):
    """
    从首页 HTML 中抓取新闻标题和链接
    Extract news titles and links from homepage soup.

    返回: 列表，元素为字典 {"title": ..., "link": ...}
    """
    print("[2/4] Extracting news headlines...")
    news_blocks = soup.find_all(
        "a",
        class_="text-base wb:text-xl font-bold hover:underline"
    )

    news_list = []
    for block in news_blocks:
        title = block.get_text(strip=True)
        href = block.get("href")
        if not href:
            continue

        full_link = urljoin(BASE_URL, href)
        news_list.append({"title": title, "link": full_link})

    print(f"    Found {len(news_list)} news items.")
    return news_list


def fetch_article_image(article_url):
    """
    进入新闻详情页，抓取第一张图片 URL
    Visit article page and extract first image URL (if any).
    """
    try:
        res = requests.get(article_url, timeout=10)
        res.raise_for_status()
        article_soup = BeautifulSoup(res.text, "html.parser")

        img_tag = article_soup.find("img")
        if img_tag and img_tag.get("src"):
            img_url = urljoin(BASE_URL, img_tag.get("src"))
            return img_url
        else:
            return "No Image Found"
    except Exception as e:
        print(f"    [WARN] Failed to fetch image from {article_url}: {e}")
        return "Error loading article"


def scrape():
    """
    主流程：
    1. 获取首页
    2. 抓取标题和链接
    3. 对每篇文章抓取图片
    4. 保存到 CSV
    Main pipeline for scraping and saving data.
    """
    soup = fetch_homepage()
    news_list = extract_headlines(soup)

    print("[3/4] Fetching images from each article...")
    results = []

    for idx, item in enumerate(news_list, start=1):
        print(f"    ({idx}/{len(news_list)}) {item['title']}")
        img_url = fetch_article_image(item["link"])
        results.append(
            {
                "title": item["title"],
                "link": item["link"],
                "image": img_url,
            }
        )

    # 确保输出目录存在 / Ensure output directory exists
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    print("[4/4] Saving results to CSV...")
    df = pd.DataFrame(results)
    df.to_csv(OUTPUT_FILE, index=False, encoding="utf-8")

    print("\nDone! 🎉")
    print(f"Saved {len(results)} rows to: {OUTPUT_FILE}")


if __name__ == "__main__":
    scrape()

