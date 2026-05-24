import requests
from bs4 import BeautifulSoup
import re
import html5lib
import os


def get_html(url):
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        response.encoding = 'utf-8'

        html_content = response.text
        soup = BeautifulSoup(html_content, "html5lib")

    except requests.exceptions.RequestException as e:
        print("请求失败:", e)
    return soup

def get_content(soup, author=None):
    trs = soup.body.find_all('tr', class_='floor')
    with_author = author is not None
    
    
    if not author:
        first = trs[0]
        author = first.p.a.text
    author_floors = [tr for tr in trs if tr.p.a.text == author]
    author_floors
    author_texts = [tr.find_all('div', class_='textblock') for tr in author_floors]
    result_texts = []

    for t in author_texts:
        result_texts.append('\n'.join([div.text for div in t]))

    if not with_author: return author, result_texts
    else: return result_texts

if __name__ == '__main__':
    os.makedirs('data', exist_ok=True)
    tid_list = list(range(8971, 9057))
    for tid in tid_list:
        url = f"https://www.chexie.net/bbs/content/?bid=2&tid={tid}&p=1"

        soup = get_html(url)
        if not '自述' in soup.title.text: continue
        author, results = get_content(soup)
        # print(results)

        m = re.search(r'p=(\d+)', url)
        i = 2

        while True:
            try:
                new_url = re.sub(r'p=\d+', f'p={i}', url)
                soup = get_html(new_url)
                if soup.title.text == '没有这个帖子= =': break
                results.extend(get_content(soup, author))
                i += 1
            except requests.exceptions.RequestException:
                break

        with open(f'data/{tid}-{author}.txt', 'w', encoding='utf-8') as f:
            f.write('\n'.join(results))

