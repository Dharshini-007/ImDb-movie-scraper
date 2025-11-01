from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd
import time
import json

# Setup Chrome
options = webdriver.ChromeOptions()
options.add_argument("--headless")
options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
driver.get("https://www.imdb.com/chart/top/")
time.sleep(5)

# Locate movie items
movies = driver.find_elements(By.CSS_SELECTOR, "div.cli-children")

titles, years, ratings, ranks = [], [], [], []

for rank, movie in enumerate(movies, start=1):
    try:
        title = movie.find_element(By.CSS_SELECTOR, "h3.ipc-title__text").text
        title = title.replace(f"{rank}. ", "")  # remove numbering
        year = movie.find_element(By.CSS_SELECTOR, "span.sc-caa65599-7").text
        rating = movie.find_element(By.CSS_SELECTOR, "span.ipc-rating-star--rating").text

        titles.append(title)
        years.append(int(year))
        ratings.append(float(rating))
        ranks.append(rank)
    except Exception as e:
        continue

driver.quit()

# Store in DataFrame
df = pd.DataFrame({
    "Rank": ranks,
    "Title": titles,
    "Year": years,
    "Rating": ratings
})

# Save CSV + JSON
df.to_csv("imdb_top250.csv", index=False)
df.to_json("imdb_top250.json", orient="records")

print("✅ IMDb data scraped and saved to imdb_top250.csv & imdb_top250.json")
