
import requests
from bs4 import BeautifulSoup

headers = {"User-Agent": "Mozilla/5.0"}


def scrape_techcrunch_articles(pages=10):
    base_url = "https://techcrunch.com/category/startups/page/{}/"
    articles = []
    
    for page in range(1, 10):  
        url = base_url.format(page)
        response = requests.get(url, headers=headers)
        soup = BeautifulSoup(response.text, "html.parser")
        
        for a in soup.find_all("a", href=True):
            link = a["href"]
            if link and "techcrunch.com" in link and ("raise" in link or "funding" in link):
                articles.append(link)

    articles = list(set(articles))
    return articles


def get_article_text(url):
    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, "html.parser")
    paragraphs = soup.find_all("p")
    article_text = " ".join([p.get_text() for p in paragraphs])
    return article_text