import requests


m_uil= 'https://vv.jisuzyv.com/play/YerKMvwa/index.m3u8'
header={'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36 Edg/138.0.0.0'}
#请求
m_resp = requests.get(m_uil)
#保存数据
with open('aa.mp4','ab')as f:
    f.write(m_resp.content)



