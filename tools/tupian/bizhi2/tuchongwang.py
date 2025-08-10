import requests

url = 'https://photo.tuchong.com/2673230/l/754076505.webp'

headers = {
    'user-agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36 Edg/138.0.0.0',
    'referer':'https://stock.tuchong.com/'
}

resp = requests.get(url=url, headers=headers)
with open('tp/tuchong.jpg','wb') as f:
    f.write(resp.content)