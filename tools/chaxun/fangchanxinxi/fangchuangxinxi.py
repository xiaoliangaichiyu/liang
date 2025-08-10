import requests
import pandas as pd
from lxml import etree

# 初始化数据列表（放在循环外）
data = []

# 循环爬取91-95页（注意range是左闭右开，96才会包含95）
for page in range(91, 96):
    # 动态生成每页URL，使用当前页码page
    url = f'https://newhouse.fang.com/house/s/b{page}/'
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36 Edg/138.0.0.0',
        'Referer': 'https://newhouse.fang.com/loupan/',
        # 建议添加Cookie（从浏览器复制），否则可能爬不到数据
        'Cookie': '请替换为你浏览器中的Cookie值'
    }

    try:
        resp = requests.get(url, headers=headers, timeout=10)
        resp.encoding = 'utf-8'

        # 解析页面
        e = etree.HTML(resp.text)

        # 优化XPath，使用contains匹配class（避免class带空格等问题）
        texts = e.xpath('//div[contains(@class, "nlcd_name")]/a/text()')
        titles = e.xpath('//div[contains(@class, "address")]/a/@title')
        prs = e.xpath('//div[contains(@class, "nhouse_price")]/span/text()')
        phs = e.xpath('//div[contains(@class, "tel")]/p/text()')

        # 确保四个列表长度一致再添加数据
        if len(texts) == len(titles) == len(prs) == len(phs):
            for name, addr, price, phone in zip(texts, titles, prs, phs):
                # 清洗数据
                clean_name = name.strip() if name else ''
                clean_addr = addr.strip() if addr else ''
                clean_price = price.strip() if price else ''
                clean_phone = phone.strip() if phone else ''
                data.append([clean_name, clean_addr, clean_price, clean_phone])
            print(f"第{page}页爬取成功，新增{len(texts)}条数据")
        else:
            print(f"第{page}页数据长度不匹配，跳过")

    except Exception as e:
        print(f"第{page}页爬取失败：{str(e)}")

# 创建DataFrame（修正引号为英文单引号）
if data:  # 确保有数据再创建表格
    df = pd.DataFrame(data, columns=['名字', '地址', '单价', '联系方式'])
    print("\n爬取结果：")
    print(df)
    # 可选：保存为Excel或CSV
    # df.to_excel('新房数据.xlsx', index=False)
    # df.to_csv('新房数据.csv', index=False, encoding='utf-8-sig')
else:
    print("未爬取到任何数据")
