import pandas as pd
import requests
from DrissionPage import ChromiumPage
from pprint import pprint
import csv
import pandas
#创建空列表
job_list =[]
f = open('./sj/data.csv', 'w', encoding='gbk', newline='')
#写入方法
csv_wr = csv.DictWriter(f, fieldnames=[
    '职位',
    '城市',
    '区域',
    '工资',
    '公司名称',
    '规模',
    '学历要求',
    '技能',
    '公司福利'

])
#写入表头
csv_wr.writeheader()
dp = ChromiumPage()
dp.listen.start('zpgeek/search/joblist')

dp.get('https://www.zhipin.com/web/geek/jobs?query=python&city=101110100')
resp = dp.listen.wait()
resp_text = resp.response.body
text = resp_text['zpData']['jobList']
for i in text:
    dit = {
        '职位': i['jobName'],
        '城市': i['cityName'],
        '区域': i['businessDistrict'],
        '工资': i['salaryDesc'],
        '公司名称': i['brandName'],
        '规模': i['brandScaleName'],
        '学历要求': i['jobDegree'],
        '技能': ''.join(i['skills']),
        '公司福利': ''.join(i['welfareList'])
    }
    print(dit)
    #将信息写入列表中
    job_list.append(dit)
    #写入表头
    csv_wr.writerow(dit)


#转换数据
df =pd.DataFrame(job_list)
#保存为excel
df.to_excel('./sj/职位.xlsx', index=False)