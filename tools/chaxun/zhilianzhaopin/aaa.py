import pandas as pd
from DrissionPage import ChromiumPage
from pprint import pprint
from lxml import etree
import csv

jobs_list=[]
f = open('./sj/data.csv','w',encoding ='gbk',newline='')
csv_writer = csv.DictWriter(f,fieldnames=[
            'title',
            'price',
            'location',
            'xueli'

])
dp = ChromiumPage()


dp.listen.start('kw01O00U80EG06G03F01N0/p1')

dp.get('https://www.zhaopin.com/sou/jl854/kw01O00U80EG06G03F01N0/p1')

resp = dp.listen.wait()

text =resp.response.body

    #pprint(text)

e =etree.HTML(text)

title = e.xpath('//div/div[@class="jobinfo__top"]/a/text()')
price = e.xpath('//div/div[@class="jobinfo__top"]/p/text()')
location = e.xpath('//div/div[@class="jobinfo__other-info"]/div/span/text()')
xueli = e.xpath('//div/div[@class="jobinfo__other-info"]/div[3]/text()')

for t,p,l,x in zip( title, price, location, xueli):
    job_text = {'title':t,
                'price':p,
                'location':l,
                'xueli':x}

    jobs_list.append(job_text)
    csv_writer.writerow(job_text)
df = pd.DataFrame(jobs_list)
df.to_excel('./sj/jobs.xlsx',index=False)

