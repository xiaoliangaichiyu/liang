import re

import requests
from lxml  import etree

url = 'http://www.netbian.com/desk/35205.htm'
headers ={
    'user-agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36 Edg/138.0.0.0',
    'referer':'http://www.netbian.com/',
    'cookie':'JZgpfecookieinforecord=%2C1-35172%2C19-35204%2C'

}

resp = requests.get(url, headers=headers)
resp.encoding = 'gbk'
text = resp.text
"""
info,title = re.findall('<img src="(.*?)" alt="(.*?)">',text)[0]
print(info)
print(title)
"""




e = etree.HTML(text)
m_url = e.xpath('//div/div["@class = pic"]/p/a/img/@src')[1]
title =e.xpath('//div/div["@class = pic"]/p/a/img/@title')[0]
res = requests.get(url=m_url, headers=headers)
with open(fr'.\img\{title}.jpg', 'wb') as f:
    f.write(res.content)

print(title+'下载完成')    





