import requests
import json
from pprint import pprint
import re
from tqdm import tqdm
url = 'https://vd6.l.qq.com/proxyhttp'

headers = {
    'cookie':'qq_domain_video_guid_verify=b1564b32627c9a68; _qimei_uuid42=19215131b141006abcf729b2ab6b38fc78e0f032a9; pgv_pvid=5002748423; _qimei_fingerprint=78a4c2d3fcdf8b657b19aa836f98b521; _qimei_q36=; _qimei_h38=2db8bbafbcf729b2ab6b38fc02000005e19215; o_minduid=pFLOPBH1V6vpXNM5Xe1wljkfzZtD0fHI; appuser=EE5F00219ECFFC7F; _qimei_i_3=6db37182975b58dac495fd320e8d27e9f3e8a2f1105351d7b2d97a592190203e696537943c89e28f9ca3; _qimei_i_1=74e92880c108588993c6a86208d274e2febca6a0405d5181bcd97b582493206c616332c03980e0ddd39cf0f0; LPPBturn=219; pgv_info=ssid=s8097658712; video_omgid=b1564b32627c9a68; Lturn=950; LKBturn=483; LPVLturn=130; LPLFturn=281; LZCturn=604; LPSJturn=794; LBSturn=385; LVINturn=797; LPHLSturn=937; LDERturn=662; LZTturn=628',
    'referer':'https://v.qq.com/',
    'user-agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36 Edg/138.0.0.0'
}
'''
data = {"buid":"vinfoad","vinfoparam":"charge=0&otype=ojson&defnpayver=3&spau=1&spaudio=0&spwm=1&sphls=6&host=v.qq.com&refer=https%3A%2F%2Fv.qq.com%2Fx%2Fcover%2Fmzc00200x6fq63h%2Ft4101cuqtwe.html&ehost=https%3A%2F%2Fv.qq.com%2Fx%2Fcover%2Fmzc00200x6fq63h%2Ft4101cuqtwe.html&sphttps=1&encryptVer=9.2&cKey=uDp17xwYXXC1yM1Orq2-LnCjnpb8Ocr0cPTRSUtXzEul_f4uOWcvWmJKR8Gs67M9PABGxwBIw2rqCp7VHCeQghpmp7rG5tiHjLv_PnnatnPaZfOXktuBpd_IgLg95tLGgV31-IIK4JIjFjOj-NmZhE-NjjawCzIdF66cdsFdzz5jk70UOmynTHDptaxqIemxrSlkg-M_BbDaBoWwiX7uSsBkDK_qlv9BvC71CgXl1BaviS_BqOyu7myQxXaZw0af2pySApuO_cBm7THy64l64PYvrkyjWSbCwNDo4k8vGcd0IdCA2N3s6cmNnLeut5kJP7ANmOExsITvfbCpmYgjx7BF2Nn6b_9ZY6SvHftP2Mir5BxcJyRKwuMFQy9F3wI8SecmJekIcokpkphz7bhow-z9eZHVqpK-6FPRhNoy34lI5tz8ElOZgvTw4Hn54qREd7Xv9ieuZphUEAZi8m2ZnEcb8PyAs1tGGoPuGNSuMYDbUuC0lJ7pD5xrCWKBeUlTCB_gZ2CQ559ml3RchMRjxN3BfNDXcDQoGIGyTgQEBAQfBvuj&clip=4&guid=b1564b32627c9a68&flowid=666d3a7d5504093fe567ac0c92a5c276&platform=10201&sdtfrom=v1010&appVer=1.48.4&unid=&auth_from=&auth_ext=&vid=t4101cuqtwe&defn=hd&fhdswitch=0&dtype=3&spsrt=3&tm=1754105477&lang_code=0&logintoken=%7B%22access_token%22%3A%22%22%2C%22appid%22%3A%22%22%2C%22vusession%22%3A%22BM0AJdM4252_YIO-u4Uezn8IXQHdxdNtitbCDQyKZNpCYQjhzPj_RyzaYClPm8jbolXcjEKBnzXVTqsPUgLIMs7HTW-mFHIKsFfHWpKHqfytxw.O%22%2C%22openid%22%3A%22%22%2C%22vuserid%22%3A%223504669427%22%2C%22video_guid%22%3A%22b1564b32627c9a68%22%2C%22main_login%22%3A%22phone%22%7D&qimei=&spvvpay=1&spadseg=3&spav1=15&sphevcfps=61&spvideo=0&spm3u8tag=67&spmasterm3u8=3&track=undefined&spcaptiontrack=1&spcaptiontype=1&appctrl=16384&atime=0&playctrl=34&drm=288&multidrm=0","sspAdParam":"{\"ad_scene\":1,\"pre_ad_params\":{\"ad_scene\":1,\"user_type\":0,\"video\":{\"base\":{\"vid\":\"t4101cuqtwe\",\"cid\":\"mzc00200x6fq63h\"},\"is_live\":false,\"type_id\":3,\"referer\":\"https://v.qq.com/channel/cartoon\",\"url\":\"https://v.qq.com/x/cover/mzc00200x6fq63h/t4101cuqtwe.html\",\"flow_id\":\"666d3a7d5504093fe567ac0c92a5c276\",\"refresh_id\":\"\",\"fmt\":\"hd\"},\"platform\":{\"guid\":\"b1564b32627c9a68\",\"channel_id\":0,\"site\":\"web\",\"platform\":\"in\",\"from\":0,\"device\":\"pc\",\"play_platform\":10201,\"pv_tag\":\"cn_bing_com|channel\",\"support_click_scan_integration\":true,\"game_session\":\"\"},\"player\":{\"version\":\"1.48.4\",\"plugin\":\"4.2.11\",\"switch\":1,\"play_type\":\"0\"},\"token\":{\"type\":3,\"vuid\":3504669427,\"vuser_session\":\"BM0AJdM4252_YIO-u4Uezn8IXQHdxdNtitbCDQyKZNpCYQjhzPj_RyzaYClPm8jbolXcjEKBnzXVTqsPUgLIMs7HTW-mFHIKsFfHWpKHqfytxw.O\",\"app_id\":\"\",\"open_id\":\"\",\"access_token\":\"\"},\"req_extra_info\":{\"now_timestamp_s\":1754105477,\"ad_frequency_control_time_list\":{},\"ad_request_id\":\"b56763fd-c9d3-4f0c-976c-cfd75b702df3\",\"exp_ids\":[\"100000\"],\"video_played_time_ms\":0,\"playback_novelty_contexts\":[]},\"extra_info\":{}}}","adparam":"adType=preAd&vid=t4101cuqtwe&sspKey=rtmp"}
'''
data = {"buid":"vinfoad","vinfoparam":"charge=0&otype=ojson&defnpayver=3&spau=1&spaudio=0&spwm=1&sphls=6&host=v.qq.com&refer=https%3A%2F%2Fv.qq.com%2Fx%2Fcover%2Fmzc00200x6fq63h%2Ft4101cuqtwe.html&ehost=https%3A%2F%2Fv.qq.com%2Fx%2Fcover%2Fmzc00200x6fq63h%2Ft4101cuqtwe.html&sphttps=1&encryptVer=9.2&cKey=MkG3I5Zjn7y1Oc1Orq2-LnCjnpb8Ocr0cPTRSWwnzEul_f4uOWcvWmJKR8Gs67M9PABGxwBIw2r5Cp7VHCeQghpmp7rG5tiHjLv_PnnatnPaZfOXktuBpd_IgLg95tLGgV31-IIK4JIjFjOj-NmZhE-NjjawCzIdF66cdsFdzz5jk70UOmynTHDptaxqIemxrSlkg-M_BbDaBoWwiX7uSsBkDK_qlv9BvC71ChrA2gKogC-Pt8O57nCcynqx0Guf2MPBftXrjbMV7nCioepxvfcrnHvAYEfkmuHa7FV8BMVsJuf7mp6-sOuwl7W96tlGKIokz_Eko8r3dK326s45x_kE1sGoefNJMu2nf6RTlIn35EUNIjhak8BSGD4V2hZlCLMtM6cGar8_w9A_5eZvyP6nU875mMe74VvO0YIh1IsOisTLOlOhlfGmsHSv5KESd_6-8HaXIphREAhiozSZnRRP9-6J4VkSHYS1Gd39Ur2dB77nwcCoR9s7XzbbVe1mgIRgtVivQYMCZCqSggMDA08hcdw&clip=4&guid=b1564b32627c9a68&flowid=42c6645fe1639a3cc4dc5e92b00c4b6a&platform=10201&sdtfrom=v1010&appVer=1.48.4&unid=&auth_from=&auth_ext=&vid=t4101cuqtwe&defn=hd&fhdswitch=0&dtype=3&spsrt=3&tm=1754112501&lang_code=0&logintoken=%7B%22access_token%22%3A%22%22%2C%22appid%22%3A%22%22%2C%22vusession%22%3A%22BR_tWVOMyeljho8Dtw39w4vjEEtOXy0Jy6--yG_djQ_cbbXZIwN2FLutZr3djGirmeWygYCCuHYhaj_BdpRQOah8f0cpOiOWiIyybieska6VQg.O%22%2C%22openid%22%3A%22%22%2C%22vuserid%22%3A%223504669427%22%2C%22video_guid%22%3A%22b1564b32627c9a68%22%2C%22main_login%22%3A%22phone%22%7D&qimei=&spvvpay=1&spadseg=3&spav1=15&sphevcfps=61&spvideo=0&spm3u8tag=67&spmasterm3u8=3&track=undefined&spcaptiontrack=1&spcaptiontype=1&appctrl=16384&atime=0&playctrl=34&drm=288&multidrm=0","sspAdParam":"{\"ad_scene\":1,\"pre_ad_params\":{\"ad_scene\":1,\"user_type\":0,\"video\":{\"base\":{\"vid\":\"t4101cuqtwe\",\"cid\":\"mzc00200x6fq63h\"},\"is_live\":false,\"type_id\":3,\"referer\":\"https://v.qq.com/\",\"url\":\"https://v.qq.com/x/cover/mzc00200x6fq63h/t4101cuqtwe.html\",\"flow_id\":\"42c6645fe1639a3cc4dc5e92b00c4b6a\",\"refresh_id\":\"\",\"fmt\":\"hd\"},\"platform\":{\"guid\":\"b1564b32627c9a68\",\"channel_id\":0,\"site\":\"web\",\"platform\":\"in\",\"from\":0,\"device\":\"pc\",\"play_platform\":10201,\"pv_tag\":\"cn_bing_com\",\"support_click_scan_integration\":true,\"game_session\":\"\"},\"player\":{\"version\":\"1.48.4\",\"plugin\":\"4.2.11\",\"switch\":1,\"play_type\":\"0\"},\"token\":{\"type\":3,\"vuid\":3504669427,\"vuser_session\":\"BR_tWVOMyeljho8Dtw39w4vjEEtOXy0Jy6--yG_djQ_cbbXZIwN2FLutZr3djGirmeWygYCCuHYhaj_BdpRQOah8f0cpOiOWiIyybieska6VQg.O\",\"app_id\":\"\",\"open_id\":\"\",\"access_token\":\"\"},\"req_extra_info\":{\"now_timestamp_s\":1754112501,\"ad_frequency_control_time_list\":{},\"ad_request_id\":\"7fedfea0-20e0-48aa-836a-2d01a7c8cd3e\",\"exp_ids\":[\"100000\"],\"video_played_time_ms\":0,\"playback_novelty_contexts\":[]},\"extra_info\":{}}}","adparam":"adType=preAd&vid=t4101cuqtwe&sspKey=fxvp"}
resp = requests.post(url=url,json=data, headers=headers)
json_data = resp.json()
vinfo = json_data['vinfo']
info_json = json.loads(vinfo)
pprint(info_json)
m_url = info_json['vl']['vi'][0]['ul']['ui'][-1]['url']
print(m_url)

res = requests.get(url=m_url,headers=headers, json=data).text

n_url =  re.findall(',\n(.*?)\n#',res)
n_name = '/'.join(m_url.split('/')[:-1])+'/'

for i in tqdm(n_url):
    ts_url = n_name + i

    ts_content = requests.get(url=ts_url,headers=headers,).content
    with open(r'F:\wed\pythonProject\com\lianxi\tools\shipin\tengxunshipin\sp\诡异_.mp4',mode='ab') as f:
        f.write(ts_content)

















