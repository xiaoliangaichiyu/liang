import sys
import requests
from DrissionPage import ChromiumPage
import csv
data_list=[]
f = open('./sj/data.csv', 'w', encoding='utf-8', newline='')
dict = csv.DictWriter(f,fieldnames=[
    '标题',
    '用户',
    '图片',
    '评论'


])
dict.writeheader()


dp = ChromiumPage()

dp.listen.start('api/sns/web/v1/search/notes')

dp.get('https://www.xiaohongshu.com/search_result?keyword=%25E7%25BE%258E%25E9%25A3%259F&source=unknown')

text = dp.listen.wait()

text_a = text.response.body

text_b = text_a['data']['items']
headers = {
'user-agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36 Edg/138.0.0.0'
}
for i in text_b:
    title = i.get('note_card', {}).get('display_title', '无标题')
    url = i.get('note_card', {}).get('cover', {}).get('url_default', '无标题')
    nick_name = i.get('note_card', {}).get('user', {}).get('nick_name', '无标题')
    id = i['id']
    xsec_token= i['xsec_token']
    pd = ChromiumPage()
    pd.listen.start('/web/v2/comment/page')

    pd.get(fr'https://www.xiaohongshu.com/explore/{id}?xsec_token={xsec_token}')
    a_text = pd.listen.wait().response.body
    pl = a_text['data']['comments']
    for m in pl:
        b_text = m['content']




        data = {
            '标题': title,
            '用户': nick_name,
            '图片': url,
            '评论': b_text
        }
        data_list.append(data)
        dict.writerow(data)
