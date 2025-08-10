import subprocess

import requests
import re
import json



url = 'https://www.bilibili.com/video/BV11f421B7W7/?spm_id_from=333.337.search-card.all.click&vd_source=d4428a4dc46ae48d5a9da0031611402d'
headers = {
   'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36 Edg/138.0.0.0',
    'Cookie' : 'LIVE_BUVID=AUTO6517394514136093; buvid3=B7190BB5-AC53-12DD-387A-9F283C4D916F10107infoc; b_nut=1740137210; _uuid=2814E534-D521-10E43-DB7C-CB35F1935AB510668infoc; buvid_fp=e0670c3aea596aab371eda59cbf737dc; enable_web_push=DISABLE; buvid4=3D8333D9-5591-250C-D324-F5233637FEFE11710-025022111-viwR%2B8c945wLVC75DtWQ8Q%3D%3D; DedeUserID=1487073361; DedeUserID__ckMd5=4986aff2338fcc0a; rpdid=0zbfAI3n6E|16Lz4wWTG|2G|3w1TMajr; fingerprint=e0670c3aea596aab371eda59cbf737dc; enable_feed_channel=ENABLE; header_theme_version=OPEN; theme-tip-show=SHOWED; theme-avatar-tip-show=SHOWED; home_feed_column=5; CURRENT_QUALITY=80; browser_resolution=2292-1062; bili_ticket=eyJhbGciOiJIUzI1NiIsImtpZCI6InMwMyIsInR5cCI6IkpXVCJ9.eyJleHAiOjE3NTQyMDk1NjUsImlhdCI6MTc1Mzk1MDMwNSwicGx0IjotMX0._UaTg3fXp-1piHtVAdTWOjnjDfv4x0QUlXi0c7ImCQk; bili_ticket_expires=1754209505; SESSDATA=b34b75ea%2C1769502366%2Cb4986%2A72CjAXZAMxJ9P-qlcj_OoDFwkSldHCEwfH3CsykelbQwrDVwHbY26SaqnlhOkKV97ZJSoSVjBnRTh6OTExTlA3X3EwWm9Nai1GY1dzTHdobDNSbE9YWm9hVThwZXE0cEYySWlkdWEzOHp4WDd0SDc4QlhtZjF2V0M2RERNRW9YSGRKRTVFUVV1SDRBIIEC; bili_jct=bcf4992b099146a44a80717ef96dae1c; bmg_af_switch=1; bmg_src_def_domain=i1.hdslb.com; sid=7xwm4m1u; b_lsid=9D1104252_19864DF0023; theme-switch-show=SHOWED; bp_t_offset_1487073361=1096083685528043520; CURRENT_FNVAL=4048',
    'Referer': 'https://space.bilibili.com/10119428/upload/video'
}









resp = requests.get(url, headers=headers)
text = resp.text
title = re.findall('data-title="(.*?)" title=".*?" class="video-title special-text-indent" data-v-fe6ec38e',text)[0]
shipin = re.findall('<script>window.__playinfo__=(.*?)</script>',text)[0]
#把json字符串转换成json字典型
json_data = json.loads(shipin)
print('开始下载'+'           '+title)
#提取视频链接
video_url = json_data['data']['dash']['video'][0]['baseUrl']
audio_url = json_data['data']['dash']['audio'][0]['baseUrl']
print(video_url)
print(audio_url)
video_content = requests.get(url = video_url, headers= headers).content
audio_content = requests.get(url = audio_url, headers= headers).content

with open(r'F:\wed\pythonProject\com\lianxi\tools\shipin\bzhan\sp\b'+title+'v_.mp4','wb') as f:
    f.write(video_content)

with open(r'F:\wed\pythonProject\com\lianxi\tools\shipin\bzhan\sp\b'+title+'a_.mp3','wb') as a:
    a.write(audio_content)
print('下载完成')

# 使用原始字符串处理路径（在字符串前加r）
video_path = fr"F:\wed\pythonProject\com\lianxi\tools\shipin\bzhan\sp\b{title}v_.mp4"
audio_path = fr"F:\wed\pythonProject\com\lianxi\tools\shipin\bzhan\sp\b{title}a_.mp3"
output_path = fr"F:\wed\pythonProject\com\lianxi\tools\shipin\bzhan\sp\{title}_.mp4"

# 构建ffmpeg命令
cmd = f'ffmpeg -hide_banner -i "{video_path}" -i "{audio_path}" -c:v copy -c:a aac -strict experimental "{output_path}"'

# 执行命令
result = subprocess.run(cmd, shell=True, capture_output=True, text=True)

# 检查执行结果
if result.returncode == 0:
    print(f"成功合并成功，输出文件：{output_path}")
else:
    print(f"执行失败，错误信息：{result.stderr}")


'''
cmd = f'ffmpeg -i "F:\wed\pythonProject\com\lianxi\tools\shipin\bzhan\sp\b{title}v_.mp4" -i "F:\wed\pythonProject\com\lianxi\tools\shipin\bzhan\sp\b{title}a_.mp3" -c copy "F:\wed\pythonProject\com\lianxi\tools\shipin\bzhan\sp\{title}_.mp4"'

'''
#在外部用cmd命令合并   ffmpeg -i "F:\wed\pythonProject\com\lianxi\tools\shipin\bzhan\sp\b用乌鸦的视角看《古惑仔》陈浩南就是个废物，没山鸡啥也不是v_.mp4" -i "F:\wed\pythonProject\com\lianxi\tools\shipin\bzhan\sp\b用乌鸦的视角看《古惑仔》陈浩南就是个废物，没山鸡啥也不是a_.mp3" -c copy "F:\wed\pythonProject\com\lianxi\tools\shipin\bzhan\sp\用乌鸦的视角看《古惑仔》陈浩南就是个废物，没山鸡啥也不是_.mp4"



