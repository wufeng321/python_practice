import requests
from bs4 import BeautifulSoup

headers = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36'}

for i in range(0, 250, 25):
    response = requests.get(f'http://movie.douban.com/top250?start={i}', headers=headers)
    html = response.text
    soup = BeautifulSoup(html, 'html.parser')
    all_titles = soup.find_all('span', attrs={'class': 'title'})
    for title in all_titles:
        title_str = title.text
        if '/' not in title_str:
            print(title_str)
            with open('./douban_top250_movies_title2.txt', 'a') as f:
                f.write(title_str+'\n')