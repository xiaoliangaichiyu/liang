import requests
url = 'https://a.xmcdn.com/storages/82a3-audiofreehighqps/50/F8/GKwRIW4L-c_KACj5uwOuo6cg.m4a?sign=fae3e526e54829732cf83242252d1a2d&buy_key=www2_2e989e40-16996254:0&timestamp=1754024709056000&token=4663&duration=331'
hearders = {
'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36 Edg/138.0.0.0'
}
resp = requests.get(url, headers=hearders)

with open('aaa.mp3', 'wb') as f:
    f.write(resp.content)

