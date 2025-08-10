import requests
from lxml import etree
url = 'https://nba.hupu.com/stats/players'
headers = {
      'User-Agent' : 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36 Edg/138.0.0.0',
    'referer':'https://nba.hupu.com/'

}
resp = requests.get(url, headers=headers)



e= etree.HTML(resp.text)
name = e.xpath('//table[@class="players_table"]/tbody/tr/td[2]/a/text()')
team = e.xpath('//table[@class="players_table"]/tbody/tr/td[3]/a/text()')
type = e.xpath('//table[@class="players_table"]/tbody/tr[position() != 1]/td[1]/text()')
score = e.xpath('//table[@class="players_table"]/tbody/tr[position() != 1]/td[4]/text()')
hit = e.xpath('//table[@class="players_table"]/tbody/tr[position() != 1]/td[5]/text()')





with open('aaa.txt','w',encoding='utf-8') as f:
    for z,j,i,m,n in zip(name,team,type,score,hit):
        print(i, j, z,m,n)
        f.write(f'{i},{j},{z},{m},{n}\n')





