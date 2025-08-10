import requests

url = 'https://www.zaixiankaoshi.com/api/document/getDownLink'

headers = {
    'accept': 'application/json, text/plain, */*',
    'accept-encoding': 'gzip, deflate, br, zstd',
    'accept-language': 'zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6,',
    'authorization': '%22vIUghEByf0JlyBf87bSyTUfAq93e3dPsQyWxAtkRNbc=%22',
    'client-identifier': 'a19248a2-a62c-42a8-9358-b7ba6e4c05f9',
    'content-length': '50',
    'device': 'zaixiankaoshi',
    'origin': 'https://www.zaixiankaoshi.com',
    'platform': 'web',
    'priority': 'u=1, i',
    'request-id': '9d5d4dc3-0ce0-4c73-89fe-577da8c821eb',
    'sec-ch-ua': '"Not)A;Brand";v="8", "Chromium";v="138", "Microsoft Edge";v="138"',
    'sec-ch-ua-mobile':'?0',
    'sec-ch-ua-platform':'"Windows"',
    'sec-fetch-dest':'empty',
    'sec-fetch-mod':'cors',
    'sec-fetch-site':'same-origin',
    'sign':'e3456da2c38ae73505b2385f1d56e315',
    'timestamp': '1754454816953',
    'version': '2.4.2',
    'content-type': 'application/json;charset=UTF-8',
    'cookie': 'uu=a19248a2-a62c-42a8-9358-b7ba6e4c05f9; source=; invitation=; TDC_itoken=861565185%3A1754403806; tgw_l7_route=ea06873c0b5b1dc179659689a501a457; token=HCoB8M%2FimOfm9iybbgvkMkfAq93e3dPsQyWxAtkRNbc%3D; SOTOKEN=HCoB8M%2FimOfm9iybbgvkMkfAq93e3dPsQyWxAtkRNbc%3D',
    'referer': 'https://www.zaixiankaoshi.com/docs/detail/?id=fecca6bc01cd4df3a3637efddbcba733',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36 Edg/138.0.0.0',
}

data = {
'id':'fecca6bc01cd4df3a3637efddbcba733',
'kid':''
}

response = requests.post(url, data=data,headers=headers).json()
title = response['data']['name']
path = response['data']['path']
print(title)
print(path)
t_url = r'https://document-cdn.kaoshibao.com/'+path
print(t_url)
resp = requests.get(url=t_url, headers=headers,data = data).content
with open(title, 'wb') as f:
    f.write(resp)






