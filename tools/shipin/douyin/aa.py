'''
from DrissionPage import ChromiumPage
import time


def get_douyin_video_ids(user_url):
    # 初始化浏览器页面
    dp = ChromiumPage()

    try:
        # 启动数据包监听，针对视频发布接口
        dp.listen.start('/web/aweme/post/')

        # 访问用户主页
        dp.get(user_url)

        # 等待页面加载和数据返回，根据网络情况调整
        time.sleep(5)

        # 获取监听的响应数据
        resp = dp.listen.wait(timeout=10)

        if resp:
            try:
                # 直接使用响应体（已自动解析为字典）
                info_json = resp.response.body

                # 提取视频列表
                aweme_list = info_json.get('aweme_list', [])
                if not aweme_list:
                    print("未找到视频列表数据")
                    return []

                # 提取每个视频的ID
                video_ids = [item.get('aweme_id') for item in aweme_list if 'aweme_id' in item]
                return video_ids

            except Exception as e:
                print(f"处理数据时出错: {str(e)}")
        else:
            print("未获取到响应数据")

    except Exception as e:
        print(f"发生错误: {str(e)}")
    finally:
        # 停止监听并关闭页面
        dp.listen.stop()
        dp.quit()

    return []


if __name__ == "__main__":
    # 抖音用户主页URL
    user_url = "https://www.douyin.com/user/MS4wLjABAAAAQibgKYA1Tx0lMhNAEvd5KDlGelOWLWCv8ZQcjN7r-7M"

    # 获取视频ID列表
    video_ids = get_douyin_video_ids(user_url)

    # 打印结果
    print(f"共找到 {len(video_ids)} 个视频")
    for idx, vid in enumerate(video_ids, 1):
        print(f"视频 {idx}: {vid}")
'''
'''
from DrissionPage import ChromiumPage
#实体对象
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


'''
'''
list = info_json['aweme-list']
for i in list:
    vi_id = i['aweme_id']
'''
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




    vid_url = 'https://www.douyin.com/aweme/v1/web/aweme/post/'

    url = fr'https://www.douyin.com/user/MS4wLjABAAAAQibgKYA1Tx0lMhNAEvd5KDlGelOWLWCv8ZQcjN7r-7M?from_tab_name=main&modal_id={i})'
    print(url)