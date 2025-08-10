import pandas as pd
from DrissionPage import ChromiumPage
from pprint import pprint
import csv
jobs_list =[]
f = open('./sj/data.csv','w',encoding='gbk',newline='')
csv_writer = csv.DictWriter(f,fieldnames=[
        '职位',
        '城市',
        '工资max',
        '工资min',
        '公司名称',
        '规模' ,
        '学历要求',
        '技能',
        '公司福利'

])


dp = ChromiumPage()



for page in range(1,11):
    print(f'正在采集第{page}页数据')

    dp.listen.start('/api/job/search-pc')

    dp.get('https://we.51job.com/pc/search?jobArea=200200&keyword=python&searchType=2&keywordType=')
    dp.scroll.to_bottom()

    resp = dp.listen.wait()
    
    text = resp.response.body

    #pprint(text)

    job_list = text['resultbody']['job']['items']

    for job in job_list:
        job_li= {
            '职位': job['jobName'],
            '城市': job['jobAreaString'],
            '工资max': job['jobSalaryMax'],
            '工资min': job['jobSalaryMax'],
            '公司名称': job['jobSalaryMin'],
            '规模': job['companySizeString'],
            '学历要求': job['degreeString'],
            '技能': ''.join(job['jobTags']),
            '公司福利': ''.join(job['jobTagsForOrder'])
        }
        jobs_list.append(job_li)
        csv_writer.writerow(job_li)


    df = pd.DataFrame(jobs_list)
    df.to_excel('./sj/jobs.xlsx',index=False)
    dp.ele('css:.el-icon-arrow-right').check()


