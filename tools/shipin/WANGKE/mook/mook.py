
import execjs
import requests
import re
from Crypto.Cipher import AES
from tqdm import tqdm




url = 'https://www.imooc.com/video/24967'

header = {
    'user-agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36 Edg/138.0.0.0',
    'cookie':'imooc_uuid=bc2d72ec-ca13-4dbd-b653-52674598d40f; imooc_isnew=1; imooc_isnew_ct=1754376492; sajssdk_2015_cross_new_user=1; PSEID=8b8b69daf188f4f3f1894d4f80086155; sensorsdata2015jssdkcross=%7B%22distinct_id%22%3A%2211730267%22%2C%22first_id%22%3A%2219878fcdadbcc8-058a4a069a17754-4c657b58-1327104-19878fcdadce45%22%2C%22props%22%3A%7B%22%24latest_traffic_source_type%22%3A%22%E7%9B%B4%E6%8E%A5%E6%B5%81%E9%87%8F%22%2C%22%24latest_search_keyword%22%3A%22%E6%9C%AA%E5%8F%96%E5%88%B0%E5%80%BC_%E7%9B%B4%E6%8E%A5%E6%89%93%E5%BC%80%22%2C%22%24latest_referrer%22%3A%22%22%7D%2C%22identities%22%3A%22eyIkaWRlbnRpdHlfY29va2llX2lkIjoiMTk4NzhmY2RhZGJjYzgtMDU4YTRhMDY5YTE3NzU0LTRjNjU3YjU4LTEzMjcxMDQtMTk4NzhmY2RhZGNlNDUiLCIkaWRlbnRpdHlfbG9naW5faWQiOiIxMTczMDI2NyJ9%22%2C%22history_login_id%22%3A%7B%22name%22%3A%22%24identity_login_id%22%2C%22value%22%3A%2211730267%22%7D%2C%22%24device_id%22%3A%2219878fcdadbcc8-058a4a069a17754-4c657b58-1327104-19878fcdadce45%22%7D; loginstate=1; apsid=M3ZWZhNzA0NDNhZWYyNWU5NjhlNTNiODUzYWRmMWQAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAMTE3MzAyNjcAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAGQyY2NjODY5ZDU1ZjRmMjZjZjg0YjNkMDQxMzU2YmJmrqmRaAAAAAA%3DOW; cvde=6891a92c5e3d8-49; tgw_l7_route=77779f759ad9747d640f4f1d7a89a252',


}
resp = requests.get(url=url, headers=header)
text = resp.text

m_title =re.findall('var videoTitle = "(.*?)"',text)

m_id = re.findall(r'OP_CONFIG.mongo_id="(.+?)"', text)[0]


m_url = f'https://www.imooc.com/course/playlist/24967?t=m3u8&_id={m_id}&cdn=aliyun1'
res = requests.get(url=m_url, headers=header).json()

m_info = res['data']['info']



f = open('aaa.js',encoding ='utf-8' ).read()

m_aaa = execjs.compile(f)

r = m_aaa.call('n', m_info)


m_url = re.findall('0\n(.*?)\n#',r)[0]


m_data = requests.get(url=m_url, headers=header).json()['data']['info']


m_bbb = m_aaa.call('n',m_data)


#m3u8文件aes解密
#URI=密钥
#IV=偏移量

#提取密钥
my= re.findall('URI="(.*?)"',m_bbb)[0]
my_a = requests.get(url = my,headers=header).json()['data']['info']
my_b = m_aaa.call('n',my_a,1)
#得到列表
my_list = [i for i in my_b.values()]
#列表转成字节
key = bytes(my_list)
#解码器
ic = AES.new(key, AES.MODE_CBC)
#获取所有ts文件
ts_list= re.findall('0,\n(.*?)\n#',m_bbb)
for m in tqdm(ts_list):
    ts_content = requests.get(url=m,headers=header).content
    com = ic.encrypt(ts_content)
    with open(f'./sp/{m_title}.mp4','ab')as m:
        m.write(com)


#print(key)






