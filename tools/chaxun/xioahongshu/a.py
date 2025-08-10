import requests

url = 'https://edith.xiaohongshu.com/api/sns/web/v2/comment/page?note_id=68775fd70000000010012bac&cursor=&top_comment_id=&image_formats=jpg,webp,avif&xsec_token=ABLsmuEHBO59RfXpsxY1mjc3JtCs4iA_bQ9YJUKf3YS8E%3D'
a_url = 'https://edith.xiaohongshu.com/api/sns/web/v2/comment/page?note_id={id}&cursor=&top_comment_id=&image_formats=jpg,webp,avif&xsec_token={xsec_token}%3D'
headers = {
    'cookie':'abRequestId=353f6cd1-8651-5af3-8045-3aa1357a756e; xsecappid=xhs-pc-web; a1=1987f78a791h5bz429r4bc4kzoyn5oyr7iqkq2kja50000471020; webId=3883fb6969970c3f78e4575055cf7e26; gid=yjYWiWYfqiWJyjYWiWY0W3JTjyx2Du4JjF4DAV0S4TulvT28I2lvFA8884Wy8J882i28DfJJ; webBuild=4.75.2; acw_tc=0a0bb4db17545450442913452ee6c508c2de2f63f419cd5edb885ff328d103; websectiga=6169c1e84f393779a5f7de7303038f3b47a78e47be716e7bec57ccce17d45f99; sec_poison_id=4c25c195-336c-45bd-9630-53e58fcb344c; web_session=040069b5a89b0b5b67a6fd75a13a4bbd79a9fe; loadts=1754545565589',
    'referer':'https://www.xiaohongshu.com/',
'user-agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36 Edg/138.0.0.0'
}

response = requests.get(url, headers=headers)
print(response.json())