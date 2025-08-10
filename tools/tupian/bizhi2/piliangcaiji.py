import requests
from tqdm import tqdm
url = 'https://tuchong.com/rest/tags/%E5%A5%B3%E5%AD%A9/posts?page=1&count=20&order=weekly&before_timestamp='
headers = {
    'user-agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36 Edg/138.0.0.0',
    'referer':'https://stock.tuchong.com/'
}
response = requests.get(url=url, headers=headers).json()

card = response['postList']
for img in card:
    car = img['images']
    for i in tqdm(car):
        card_id = i['img_id']
        user_id = i['user_id']
        tp_uil = f'https://photo.tuchong.com/{user_id}/l/{card_id}.jpg'



            
        headers = {
                'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36 Edg/138.0.0.0',
                'referer': 'https://stock.tuchong.com/'
        }

        resp = requests.get(url=tp_uil, headers=headers)
        with open(f'tp/{card_id}.jpg', 'wb') as f:
            f.write(resp.content)

