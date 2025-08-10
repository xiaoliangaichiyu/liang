import requests
import execjs
import json


url = 'https://pri-cdn-tx.xiaoeknow.com/app4nseessp8638/confusion_index/1721343020pxs1nX.m3u8?sign=3f90e7bc19de1fee41227bc22e8ea542&t=6891886f&time=1754368111429&uuid=u_689178bd40f68_tLqAQqWhSC'

headers = {
    'referer':'https://app4nseessp8638.xet.citv.cn/',
    'user-agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36 Edg/138.0.0.0'
           }

response = requests.get(url, headers=headers)

text = response.text
print(text)
#读取
js_file = open('aaa.js',encoding='utf-8').read()


#编译js文件
js_code = execjs.compile(js_file)
#调用js函数
e = 'app4nseessp8638'
js_m3u8 = js_code.call('N', text, e)

print(js_m3u8)