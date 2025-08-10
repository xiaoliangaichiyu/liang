import requests
import  os
import requests
from tqdm import tqdm
import  re
z_url = 'https://comic.mkzcdn.com/chapter/v1/?comic_id=213295'
header = {'user-agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36 Edg/138.0.0.0'}
response = requests.get(url=z_url, headers=header).json()
text = response['data']
for i in text:
    id = i['chapter_id']
    title = i['title']
    print(title+'正在下载')


    path = f"mh"

    if not os.path.exists(path):
        os.makedirs(path)
 

    url = f'https://comic.mkzcdn.com/chapter/content/v1/?chapter_id={id}&comic_id=213295&format=1&quality=1&sign=a04b6d9b5df2a3857bc5888e029f6434&type=1&uid=79282681'

    headers = {
        'referer':'https://www.mkzhan.com/213295/',
        'cookie':'__login_his_sync=0; tourist_expires=1; readMode=scroll; LOGINSIGN=79282681%3Aa04b6d9b5df2a3857bc5888e029f6434; uInfo=%7B%22uid%22%3A%2279282681%22%2C%22sign%22%3A%22a04b6d9b5df2a3857bc5888e029f6434%22%2C%22mobile%22%3A%220%22%2C%22email%22%3A%22%22%2C%22username%22%3A%22mk_688dc16f12beb%22%2C%22nickname%22%3A%22%E6%BC%AB%E5%8F%8B895446%22%2C%22sex%22%3A%220%22%2C%22citycode%22%3A%220%22%2C%22birthday%22%3A%220%22%2C%22username_x%22%3A%221%22%2C%22password_x%22%3A%221%22%2C%22avatar%22%3A%22http%3A%2F%2Foss.mkzcdn.com%2Fdefault%2Fmember%2Favatar%2F10.png%22%2C%22avatar_pendant_id%22%3A%220%22%2C%22avatar_pendant%22%3A%22%22%2C%22role%22%3A%220%22%2C%22is_author%22%3A%220%22%2C%22identify%22%3A%220%22%2C%22is_first_vip%22%3A%221%22%2C%22is_first_sign_pay%22%3A%221%22%2C%22is_first_sign_pay_apple%22%3A%221%22%2C%22register_time%22%3A%221754120559%22%2C%22signd_type%22%3A%220%22%2C%22signd_type_apple%22%3A%220%22%2C%22theme_id%22%3A%220%22%2C%22status%22%3A%221%22%2C%22is_young%22%3A%220%22%2C%22comic_read_time_length%22%3A%220%22%2C%22cityname%22%3A%22%E5%8C%97%E4%BA%AC%E5%B8%82%20%E4%B8%9C%E5%9F%8E%E5%8C%BA%22%2C%22gold%22%3A%220%22%2C%22integral%22%3A%220%22%2C%22integral_expire%22%3A%220%22%2C%22card_count%22%3A%220%22%2C%22coupon_count%22%3A%220%22%2C%22ticket%22%3A%220%22%2C%22vip_end_time%22%3A%221755416559%22%2C%22read_card_end_time%22%3A%220%22%2C%22is_vip%22%3A%221%22%2C%22vip_type%22%3A%222%22%2C%22vip_baron_time%22%3A%221755416559%22%2C%22vip_viscount_time%22%3A%221755416559%22%2C%22diamond%22%3A%220%22%2C%22honour_time_knight%22%3A%220%22%2C%22honour_time_duke%22%3A%220%22%2C%22honour_time_king%22%3A%220%22%2C%22lucky%22%3A%220%22%7D; redirect_url=%2F213295%2F1056784.html',
        'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36 Edg/138.0.0.0'
    }
    num = 1
    resp = requests.get(url=url, headers=headers)
    json = resp.json()
    pages = json['data']['page']
    for page in tqdm(pages):
        id = page['page_id']
        image = page['image']
        img_content = requests.get(url=image, headers = headers).content

        with open(fr'.\mh\{title}-{num}.jpg', 'wb') as f:
            f.write(img_content)
            num += 1


