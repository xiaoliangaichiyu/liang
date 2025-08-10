from DrissionPage import ChromiumPage
import requests
import json
from pprint import pprint
import re
from tqdm import tqdm
dp = ChromiumPage()

dp.listen.start('proxyhttp')

dp.get('https://v.qq.com/x/cover/mzc00200x6fq63h/t4101cuqtwe.html')
title = dp.ele('css:.player-play-title__title').text.strip()

res = dp.listen.wait()
resp = res.response.body

vinfo = resp['vinfo']
info_json = json.loads(vinfo)
pprint(info_json)

m_url = info_json['vl']['vi'][0]['ul']['ui'][2]['url']


res = requests.get(url=m_url).text

n_url =  re.findall(',\n(.*?)\n#',res)
n_name = '/'.join(m_url.split('/')[:-1])+'/'

for i in tqdm(n_url):
    ts_url = n_name + i

    ts_content = requests.get(url=ts_url).content
    with open(fr'F:\wed\pythonProject\com\lianxi\tools\shipin\tengxunshipin\sp\t{title}_.mp4',mode='ab') as f:
        f.write(ts_content)

print(title+'下载完成')


