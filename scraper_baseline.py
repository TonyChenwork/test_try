import asyncio
import csv  # ← 加上这行，引入 Python 的表格装箱员
from playwright.async_api import async_playwright
import asyncio
from playwright.async_api import async_playwright

async def run_spider():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        page = await browser.new_page()
        
        # 【核心修改 1】提前把你要交货的文件创建好，定好表头
        csv_file = open("douban_top250.csv", "w", newline="", encoding="utf-8-sig")
        writer = csv.writer(csv_file)
        writer.writerow(["排名", "电影名称", "评分"]) # 写入第一行表头
        
        for page_num in range(10):
            start_num = page_num * 25
            target_url = f"https://movie.douban.com/top250?start={start_num}"
            
            print(f"\n[开火] 正在对准第 {page_num + 1} 页: {target_url}")
            await page.goto(target_url, wait_until="domcontentloaded")
            
            movie_items = page.locator('div.item')
            movie_count = await movie_items.count()
            
            for i in range(movie_count):
                current_movie = movie_items.nth(i)
                title_text = await current_movie.locator('span.title').first.inner_text()
                rating_text = await current_movie.locator('span.rating_num').inner_text()
                
                rank = start_num + i + 1
                print(f"Top 榜第 {rank} 名: 【{title_text}】 ---- 评分: {rating_text}")
                
                # 【核心修改 2】把这一行数据，直接砸进 CSV 表格里
                writer.writerow([rank, title_text, rating_text])
                
            await asyncio.sleep(1)
            
        # 【核心修改 3】数据全部拉完了，关上箱子封条
        csv_file.close()
        print("\n" + "="*40 + "\n[大获全胜] 全量数据已完美打包成：douban_top250.csv！可以直接交货给老外了！")
        await browser.close()

if __name__ == "__main__":
    asyncio.run(run_spider())