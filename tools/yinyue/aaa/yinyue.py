import requests

#导入哈希
import hashlib
header={'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36 Edg/138.0.0.0'}

#导入列表

m_uil= 'http://m804.music.126.net/20250801114226/709d6cea088f8c27e4df0a2da9ab8f0d/jdymusic/obj/wo3DlMOGwrbDjj7DisKw/46022484545/2895/c1d2/bde2/1f9952c9e9012f7aa339eb3bfda2e74f.mp3?vuutv=ZOjtGPHqAPXVi1FaS90M8tYaZA+pDcwjKb9iPPxNUDFYj3idO3vb89uz/c680iVDgyDGf0bxNPNNa7VLGj0Ma0VftVY4MWBXOzeYW0bjmBg=&authSecret=0000019863a26d7717090a3278e00006'
#请求
m_resp = requests.get(m_uil)
#保存数据
with open('bbb.mp3', 'wb')as f:
    f.write(m_resp.content)

