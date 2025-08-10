import requests
from lxml import etree

url = 'https://www.k2r2.com/meinv_v19352/'
headers = {
      'User-Agent' : 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36 Edg/138.0.0.0'
}

resp = requests.get(url, headers=headers)
resp.encoding='utf-8'
#print(resp.text)
e = etree.HTML(resp.text)
tp_urls = e.xpath('//div[@class="il_img"]/a/@img')


#tp_name = e.xpath('//div[@class="il_img"]/a/@title')

n = 0
for u, in zip (tp_urls):

    tp_urls = f'https://www.k2r2.com/{u}'
    print(tp_urls,n)
    n = n + 1


    img = requests.get(tp_urls,headers=headers)
    with open(fr'F:\wed\pythonProject\com\lianxi\tools\tupian\pitu\imgs\{n}.jpg','wb') as f:
        f.write(img.content)

