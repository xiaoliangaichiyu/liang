import csv

from DrissionPage import ChromiumPage
import requests


job_list =[]
f = open('./sj/data.csv', 'w', encoding='utf-8', newline='')
#写入方法
csv_wr = csv.DictWriter(f, fieldnames=[
    '名字',
    '图片',
    '价格',
    '地区',
    '商品id',


])
#写入表头
csv_wr.writeheader()
dp = ChromiumPage()

dp.listen.start('/h5/mtop.taobao.idlemtopsearch.pc.search/')

dp.get('https://www.goofish.com/search?spm=a21ybx.home.categories.3.4c053da6cWzdut&q=%E7%94%B5%E8%84%91')

text = dp.listen.wait()

text_json = text.response.body
text = text_json['data']['resultList']
headers = {
'user-agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36 Edg/138.0.0.0'
}

for i in text:
    picUrl = i['data']['item']['main']['exContent']['picUrl']
    resp = requests.get(url=picUrl, headers=headers)
    data = {
        '名字' : i['data']['item']['main']['exContent']['title'],
        '图片' : resp,
        '价格' : i['data']['item']['main']['exContent']['price'][1]['text'],
        '地区' : i['data']['item']['main']['exContent']['area'],
        '商品id': i['data']['item']['main']['exContent']['itemId']
    }
    # 将信息写入列表中
    job_list.append(data)
    # 写入表头
    csv_wr.writerow(data)


