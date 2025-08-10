import requests
import parsel
from tqdm import tqdm
headers ={
    'cookie':'uuid_tt_dd=10_18635390030-1749048973811-893455; fid=20_52856038062-1749048974727-676198; UserName=2401_85000311; UserInfo=6b778b4f98d843e1b896b0b55d986add; UserToken=6b778b4f98d843e1b896b0b55d986add; UserNick=2401_85000311; AU=DA2; UN=2401_85000311; BT=1749049023176; p_uid=U010000; csdn_newcert_2401_85000311=1; c_dl_fref=https://so.csdn.net/so/search; c_dl_prid=1752647821727_846222; c_dl_rid=1752647842977_123856; c_dl_fpage=/download/weixin_47142014/88730816; c_dl_um=distribute.pc_search_result.none-task-download-2%7Eall%7Einsert_commercial%7Edefault-2-90535820-null-null.142%5Ev102%5Epc_search_result_base4; c_adb=1; c_ab_test=1; historyList-new=%5B%5D; c_utm_source=cknow_so_nontop_query; dc_session_id=10_1754456631230.565892; c-sidebar-collapse=0; bc_bot_session=17544566332a9679ea7d622f4e; utm_source=cknow_so_nontop_query; dc_sid=3e615a26909c499e171db588038ebe4f; c_first_ref=cn.bing.com; c_first_page=https%3A//www.csdn.net/; c_dsid=11_1754457046827.225529; c_segment=15; https_waf_cookie=3c62cd09-5d72-43ab0d4db86048db440999ec4f65720ae003; creativeSetApiNew=%7B%22toolbarImg%22%3A%22https%3A//img-home.csdnimg.cn/images/20231011044944.png%22%2C%22publishSuccessImg%22%3A%22https%3A//img-home.csdnimg.cn/images/20240229024608.png%22%2C%22articleNum%22%3A0%2C%22type%22%3A0%2C%22oldUser%22%3Afalse%2C%22useSeven%22%3Atrue%2C%22oldFullVersion%22%3Afalse%2C%22userName%22%3A%222401_85000311%22%7D; fe_request_id=1754457061001_6788_2946051; c_pref=https%3A//www.csdn.net/; c_ref=https%3A//so.csdn.net/so/search%3Fspm%3D1000.2115.3001.4501%26q%3Dpython%26t%3D%26u%3D; c_utm_relevant_index=1; relevant_index=1; waf_captcha_marker=5318ed5f23ef7b5ae726bbbd88edd1d51941af95ffdfaf9e9e48bd0d5aa50418; c_utm_medium=distribute.pc_search_result.none-task-blog-2%7Eall%7Etop_positive%7Edefault-1-120851261-null-null.142%5Ev102%5Epc_search_result_base4; c_utm_term=python; c_page_id=default; log_Id_pv=7; referrer_search=1754457077615; log_Id_click=10; bc_bot_token=10017544566332a9679ea7d622f4e0c91fc; bc_bot_rules=-; bc_bot_fp=50cb09dc21e0760092929b4aeb2bc55a; dc_tos=t0k3rn; log_Id_view=320',
    'referer':'https://so.csdn.net/so/search?spm=1000.2115.3001.4501&q=python&t=&u=',
    'user-agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36 Edg/138.0.0.0',

}
a_url = 'https://so.csdn.net/api/v3/search?q=python&t=all&p=1&s=0&tm=0&lv=-1&ft=0&l=&u=&ct=-1&pnt=-1&ry=-1&ss=-1&dct=-1&vco=-1&cc=-1&sc=-1&akt=-1&art=-1&ca=-1&prs=&pre=&ecc=-1&ebc=-1&ia=1&dId=&cl=-1&scl=-1&tcl=-1&platform=pc&ab_test_code_overlap=&ab_test_random_code=&trace_id=91530110dd9da2ae99637cc2ab8a0893'

re = requests.get(url=a_url, headers=headers).json()
text = re['result_vos']
for i in tqdm(text):
    title = i['title']
    a_url = i['url']
    print(title)
    print(a_url)
    #url = 'https://blog.csdn.net/m0_58523831/article/details/120851261?ops_request_misc=%257B%2522request%255Fid%2522%253A%25229d0bde7b53012f6128df14aa1608fc1f%2522%252C%2522scm%2522%253A%252220140713.130102334..%2522%257D&request_id=9d0bde7b53012f6128df14aa1608fc1f&biz_id=0&utm_medium=distribute.pc_search_result.none-task-blog-2~all~top_positive~default-1-120851261-null-null.142^v102^pc_search_result_base4&utm_term=python&spm=1018.2226.3001.4187'

    response = requests.get(url=a_url, headers=headers).text

    # 将字符串数据解析成可解析队形  persal解析方法
    selector = parsel.Selector(response)

    title = selector.css('#articleContentId::text').get()
    neirong = selector.css('#content_views').get()

    html_str = '''
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <title>Title</title>
    </head>
    <body>
    {article}
    </body>
    </html>
    '''
    # 字符串格式化的方法
    html_data = html_str.format(article=neirong)
    print(html_data)
    with open(f'./wj/{title}.html', 'w', encoding='utf-8') as f:
        f.write(html_data)
