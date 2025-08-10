import re
from tqdm import tqdm
import requests

a_url = 'https://wallhaven.wpcoder.cn/search?q=id%3A84&page=1'
headers = {
    'user-agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36 Edg/138.0.0.0'
}
req = requests.get(url=a_url, headers=headers)

car_id = re.findall('data-wallpaper-id="(.*?)"', req.text)
print(car_id)
for c_id in tqdm(car_id):
    print(c_id)
    url = f'https://wallhaven.wpcoder.cn/w/{c_id}'
    headers = {
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36 Edg/138.0.0.0'
    }

    resp = requests.get(url=url, headers=headers)
    card_url = re.findall('src="(.*?)"', resp.text)[2]
    res = requests.get(url=card_url, headers=headers)
    with open(f'./tp/{c_id}.png', 'wb') as f:
        f.write(res.content)



