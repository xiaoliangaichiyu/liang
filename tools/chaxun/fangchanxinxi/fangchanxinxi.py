import requests
from lxml import etree

form_data = {
    'type': '1',
    'name': '',
    'area': '北京市',
    'city': '北京市',
    'city1': '==请选择==',
    'city2': '==请选择==',
    'xmxz': '1',
    'state': '2',
    'money': '',
    'money1': '',
    'number': '0',
    'fid1': '',
    'fid2': '',
    'fid3': '',
    'order': '2',
    'page': '1',
    'include': '0',
}
#请求
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36 Edg/138.0.0.0',
    'Referer' : 'https://www1.rmfysszc.gov.cn/projects.shtml?x=1&s=2&o=2'
}
resp = requests.post('https://www1.rmfysszc.gov.cn/ProjectHandle.shtml', data=form_data, headers=headers)

print(resp.text)

e = etree.HTML(resp.text)
#标题
titles = e.xpath('//div[@class="product"]/div[@class="p_img"]/a/@title')
#起拍价
price1 = e.xpath('//div[@class="product"]/pitu/strong')
#评估价
price2 = e.xpath('//div[@class="prod-guj"]/pitu[1]/span')
for t,p1,p2 in zip(titles,price1,price2):
    print(f'名称{t}起拍价{p1}评估价{p2}')





