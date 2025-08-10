import requests
import re
import json
from urllib.parse import unquote
from DrissionPage import ChromiumPage
dp = ChromiumPage()
#监听数据包
dp.listen.start('/web/aweme/post/')
dp.get('https://www.douyin.com/user/MS4wLjABAAAAQibgKYA1Tx0lMhNAEvd5KDlGelOWLWCv8ZQcjN7r-7M')

#获取数据包
resp = dp.listen.wait()

info_json = resp.response.body
aweme_list = info_json.get('aweme_list', [])

video_ids = [item.get('aweme_id') for item in aweme_list if 'aweme_id' in item]
for i in video_ids:
    print(i)

    url = f' https://www.douyin.com/user/MS4wLjABAAAAQibgKYA1Tx0lMhNAEvd5KDlGelOWLWCv8ZQcjN7r-7M?modal_id={i}'
    headers = {
        'cookie': 'douyin.com; UIFID_TEMP=c4683e1a43ffa6bc6852097c712d14b81f04bc9b5ca6d30214b0e66b4e3852809b1f27d9af642f8225f2d717008ff9c9f5c6a7290d4c4b7b2c7b3917f6d46f49ddddb21f14e9c75907ac10c1cd5cf76b; hevc_supported=true; xgplayer_user_id=873373393320; fpk1=U2FsdGVkX18q2fyhQioK0HuZJVdylRCusNhhSTu0D7/+uIovpoty2cztDVc2mfYQQOftdbJLJicYKkACIMOkew==; fpk2=5f4591689f71924dbd1e95e47aec4ed7; UIFID=c4683e1a43ffa6bc6852097c712d14b81f04bc9b5ca6d30214b0e66b4e38528020ccb15d2ccc11e96128cdea4c3b655250e142b1aa4502b5b14d8c57b3b389ec4e2db4f960e0835851cb98c9e36ac4326a060aa80d3f221b62bcbce09256af74421bc893d900848ea4cd81d9507efa9690e12d611773640e6c4a40019693bb77a3eaae2d3f63aa41742929f2915b67794cee706d662c7398a25f70918dafd407; live_use_vvc=%22false%22; __live_version__=%221.1.2.9486%22; n_mh=-RlEP_EQwwpE8diPx0YPMLkJc1cv3eJjuVRRB5Nk9L8; SelfTabRedDotControl=%5B%5D; SearchMultiColumnLandingAbVer=1; SEARCH_RESULT_LIST_TYPE=%22multi%22; csrf_session_id=50596995cc719ec32295028dc26378bc; xgplayer_device_id=89662519414; is_dash_user=1; bd_ticket_guard_client_web_domain=2; passport_csrf_token=607878540d86fad87c6ef89aad87879e; passport_csrf_token_default=607878540d86fad87c6ef89aad87879e; __security_mc_1_s_sdk_crypt_sdk=6b81f45d-4c16-b33c; __security_mc_1_s_sdk_cert_key=74dbc7e4-4c25-9174; passport_mfa_token=Cjf9WHGNqNNog%2BF9im2fnb%2FVLa%2FYIrkBzOt%2Fs%2Bub7uQk3jjG%2FbPUpje3Pml2nVEXm%2Bgpsp3SM8fIGkoKPAAAAAAAAAAAAABPTX2tDxrpESczJILJMABWEWtrlkIGEgbrIjrFtLJv3ozKb1k5Y2QHPuGENUYBb0SrnhCup%2FgNGPax0WwgAiIBA3SXA18%3D; d_ticket=ee8b16f20142fb41fd3de3b04e20012723c3e; passport_assist_user=CkGGaDToe_kj6b8IJuX6Y0xvyubLMlCsCr85PW03_2MNoEi4HA0tV5sVmLlr2K674wXzqbAEtqGi5Orqw9knos1dsBpKCjwAAAAAAAAAAAAAT02-7A3yY3WlkkZwZwjT-FNRI7aySrCpeORI26tnLewFge1EctqTXcwvj5bBxMikyIIQx6f4DRiJr9ZUIAEiAQPSOlka; sid_guard=ea95b3f2e56419016ac6653394626d95%7C1754054249%7C5184000%7CTue%2C+30-Sep-2025+13%3A17%3A29+GMT; uid_tt=22a57a42cf4eefc53497d4192afb1172; uid_tt_ss=22a57a42cf4eefc53497d4192afb1172; sid_tt=ea95b3f2e56419016ac6653394626d95; sessionid=ea95b3f2e56419016ac6653394626d95; sessionid_ss=ea95b3f2e56419016ac6653394626d95; session_tlb_tag=sttt%7C10%7C6pWz8uVkGQFqxmUzlGJtlf_________PrNquz0WX5jE-7Pcb8mLGJABGQ9daSxHWugzGWDESPyA%3D; is_staff_user=false; sid_ucp_v1=1.0.0-KDI2MTU4NTE0NWZkMjJkNDQ2YmZkNGYxYmRjNzMxMzcxNjAxMmIxMjgKIQjehNHR2vSqBBDp_LLEBhjvMSAMMKTL6uoFOAdA9AdIBBoCbHEiIGVhOTViM2YyZTU2NDE5MDE2YWM2NjUzMzk0NjI2ZDk1; ssid_ucp_v1=1.0.0-KDI2MTU4NTE0NWZkMjJkNDQ2YmZkNGYxYmRjNzMxMzcxNjAxMmIxMjgKIQjehNHR2vSqBBDp_LLEBhjvMSAMMKTL6uoFOAdA9AdIBBoCbHEiIGVhOTViM2YyZTU2NDE5MDE2YWM2NjUzMzk0NjI2ZDk1; login_time=1754054249821; _bd_ticket_crypt_cookie=86acae346745445624bb4552f91a2329; __security_mc_1_s_sdk_sign_data_key_web_protect=486f6fae-4b88-a306; __security_server_data_status=1; __ac_nonce=0688cbe6a009819992af1; __ac_signature=_02B4Z6wo00f01ga3oVQAAIDBmNMBxPpBqtYGl6XAAOkv93; publish_badge_show_info=%220%2C0%2C0%2C1754054252754%22; FOLLOW_LIVE_POINT_INFO=%22MS4wLjABAAAA0un4CGpHTJf7pRtnYRwuBdCF6bNWnTsDIO6p_05Q1p_KsojqCyXfOfHTa0SLP-Tv%2F1754064000000%2F1754054277304%2F1754054253078%2F0%22; enter_pc_once=1; s_v_web_id=verify_mdsumnbt_Sbc1c15Q_kqri_4zhX_8pql_Gb5mMXrgCmNO; douyin.com; device_web_cpu_core=12; device_web_memory_size=8; architecture=amd64; dy_swidth=1536; dy_sheight=864; stream_recommend_feed_params=%22%7B%5C%22cookie_enabled%5C%22%3Atrue%2C%5C%22screen_width%5C%22%3A1536%2C%5C%22screen_height%5C%22%3A864%2C%5C%22browser_online%5C%22%3Atrue%2C%5C%22cpu_core_num%5C%22%3A12%2C%5C%22device_memory%5C%22%3A8%2C%5C%22downlink%5C%22%3A10%2C%5C%22effective_type%5C%22%3A%5C%224g%5C%22%2C%5C%22round_trip_time%5C%22%3A50%7D%22; my_rd=2; xg_device_score=7.476045758716483; WallpaperGuide=%7B%22showTime%22%3A1754054206506%2C%22closeTime%22%3A0%2C%22showCount%22%3A1%2C%22cursor1%22%3A16%2C%22cursor2%22%3A4%7D; strategyABtestKey=%221754054440.871%22; biz_trace_id=1f275fcd; passport_fe_beating_status=true; bd_ticket_guard_client_data=eyJiZC10aWNrZXQtZ3VhcmQtdmVyc2lvbiI6MiwiYmQtdGlja2V0LWd1YXJkLWl0ZXJhdGlvbi12ZXJzaW9uIjoxLCJiZC10aWNrZXQtZ3VhcmQtcmVlLXB1YmxpYy1rZXkiOiJCRTJrNS9vS2M2amZTVkM0VzVKVFhTWlVsYzFmNHZLQ2MvWWNGeDVybytGVjBXVTIwK0ZlYkozRkZLaUFMNDR5UGtyMkxCcVMzY2xJT0U4WVVZR2c0RFU9IiwiYmQtdGlja2V0LWd1YXJkLXdlYi12ZXJzaW9uIjoyfQ%3D%3D; home_can_add_dy_2_desktop=%221%22; volume_info=%7B%22isUserMute%22%3Afalse%2C%22isMute%22%3Afalse%2C%22volume%22%3A0.211%7D; ttwid=1%7CVfCIO8huzmQyLLfLSb5Me_mN7rcvbCQjpnQyAyUo3G8%7C1754055012%7C9513b53890501cf5b700e768e1b7c4723ccaa12fbd8f6e78319cd0db2a395e45; odin_tt=bd636bd5c0a6b9fe067aab179cdbb09392772ed2cdb404a47ea73b11d6a3e4a9f2b9aa804e457f8593c925063d1d5e2b1cc7378611c37b88c72dba85f395c1b3; playRecommendGuideTagCount=5; totalRecommendGuideTagCount=5; IsDouyinActive=false',
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36 Edg/138.0.0.0',
        'referer': 'https://www.douyin.com/'
    }
    resp = requests.get(url, headers=headers)

    text = resp.text

    shipin = re.findall('<script id="RENDER_DATA" type="application/json">(.*?)</script>', text)[0]
    json_str = unquote(shipin)

    json_data = json.loads(json_str)
    title = json_data['app']['videoDetail']['desc']

    video_url = json_data['app']['videoDetail']['video']['bitRateList'][0]['playAddr'][0]['src']
    d_resp = requests.get(url=video_url, headers=headers)
    with open(r'F:\wed\pythonProject\com\lianxi\tools\shipin\douyin\sp\d' + title + 'd_.mp4', 'wb') as f:
        f.write(d_resp.content)
    print(title + '下载完成')
dp.close()




