import re

import requests

url = 'https://wallhaven.wpcoder.cn/w/j35r2w'
headers = {
    'user-agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36 Edg/138.0.0.0'
}

resp = requests.get(url = url , headers = headers)
card_url = re.findall('src="(.*?)"', resp.text)[2]
res = requests.get(url = card_url, headers = headers)
with open('./tp/wallhaven.png', 'wb') as f:
    f.write(res.content)



