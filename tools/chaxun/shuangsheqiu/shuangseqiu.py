import requests

from lxml import etree

url = 'https://m.500.com/datachart/ssq/jb.html'

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36 Edg/138.0.0.0',
    'Referer' : 'https://m.500.com/'
}

resp = requests.get(url,headers=headers)

resp.encoding = 'utf-8'

e = etree.HTML(resp.text)

qihao = e.xpath('//tbody/tr/td[@class="itm-qih"]/text()')
#red = e.xpath('//tbody/tr/td[@class="on"]/span/text()')
#red = e.xpath('//tbody/tr/td/span[parent::td[@class="on"]]/text()')
blue = e.xpath('//tbody/tr/td[@class="on-blue"]/span/text()')
texts = e.xpath('//tbody/tr/td/span[parent::td[@class="on"]]/text()')
#for b in zip(blue):
#    print(b)
group_size = 6
groups = [texts[i:i+group_size] for i in range(0, len(texts), group_size)]
"""
if len(qihao) > 4:
   qihao = qihao[:-4]
   for group in enumerate(groups):
       print(group)
for q,b in zip(qihao,blue):
    print(q,b)
    """

with open('双色球.txt','a',encoding='utf-8') as f:
    if len(qihao) > 4:
        qihao = qihao[:-4]
        for group in enumerate(groups):
            print(group)
            for q, b in zip(qihao, blue):
               print(q, b)
               f.write(f"第{q}期：红球{group}蓝球{b}\n")

           #print(print(f"第{q}期：红球{group}蓝球{b}")")


#for i, group in enumerate(groups, 1):
#    print(f"第{q}期：红球{group}蓝球{b}")






