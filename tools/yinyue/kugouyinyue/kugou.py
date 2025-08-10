import requests
import hashlib
import re
import json
import time
from pprint import pprint

def getsign(t,):
    s = [
    "NVPh5oo715z5DIWAeQlhMDsWXXQV4hwt"
    "appid=1014"
    f"clienttime={t}"
    "clientver=1000"
    "dfid=3x70eF3Wvcxe0kCS512no16y"
    "mid=bb1ca4d62c1ad23de154d7d55c89e0df"
    "srcappid=2919"
    "uuid=1754560132600"
    "{\"userid\":\"1823628363\",\"plat\":103,\"m_type\":0,\"vip_type\":0,\"own_ads\":{}}"
    "NVPh5oo715z5DIWAeQlhMDsWXXQV4hwt"
]

# 合并字符串
    string = "".join(s)
# 通过md5加密算法处理
    signater = hashlib.md5(string.encode('utf-8')).hexdigest()
    return signater

a_url = 'https://complexsearch.kugou.com/v2/search/song'
a_params = {
    'callback': 'callback123',
    'srcappid': '2919',
    'clientver': '1000',
    'clienttime': '1754550312317',
    'mid': 'bb1ca4d62c1ad23de154d7d55c89e0df',
    'uuid': 'bb1ca4d62c1ad23de154d7d55c89e0df',
    'dfid': '3x70eF3Wvcxe0kCS512no16y',
    'keyword': '门尼',
    'page': '1',
    'pagesize': '30',
    'bitrate': '0',
    'isfuzzy': '0',
    'inputtype': '0',
    'platform': 'WebFilter',
    'userid': '1823628363',
    'iscorrection': '1',
    'privilege_filter': '0',
    'filter': '10',
    'token': '8db6ecc42501562a2d8755c418f452865f4724f4f2c0a913d1e32871ed486380',
    'appid': '1014',
    'signature': 'c7ee6b78e46b6b526d6d953251828aa8'
}
headers = {
    'user-agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36 Edg/138.0.0.0',
    'referer': 'https://www.kugou.com/'

}
respon = requests.get(a_url, params=a_params, headers=headers)
text= respon.text
a_text =re.findall('callback123\((.*)',text)[0][:-1]


a_text_json = json.loads(a_text)

info_list = a_text_json['data']['lists']
for i in info_list:
    mu_id= i['EMixSongID']
    #获取时间戳
    t = int (time.time()*1000)
    signture = getsign(t)
    url = f'https://wwwapi.kugou.com/play/songinfo?srcappid=2919&clientver=20000&clienttime={t}&mid=bb1ca4d62c1ad23de154d7d55c89e0df&uuid=bb1ca4d62c1ad23de154d7d55c89e0df&dfid=3x70eF3Wvcxe0kCS512no16y&appid=1014&platid=4&encode_album_audio_id={mu_id}&token=8db6ecc42501562a2d8755c418f452865f4724f4f2c0a913d1e32871ed486380&userid=1823628363&signature={signture}'
    print(url )
    exit()
    resp = requests.get(url=url, headers=headers).json()

    
    title = resp['data']['audio_name']
    s_url = resp['data']['play_backup_url']

    res = requests.get(url=s_url, headers=headers)
    with open('./gq/'+title+'.mp3', 'wb') as f:
        f.write(res.content)
