import requests
from lxml import etree

url = f'https://www.a897756d.cfd/book/64244/1.html'
while True:
    header = {
          'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36 Edg/138.0.0.0'
}

    #发送请求
    resp = requests.get(url)
    resp.encoding = 'utf-8'
    #响应
    e = etree.HTML(resp.text)
    datas = e.xpath('string(//div[@class="Readarea ReadAjax_content"])')
    title = e.xpath('string(//h1[@class="wap_none"])')
    # 获取下一章URL列表
    next_url_list = e.xpath('//div[@class="Readpage pc_none"]/a[3]/@href')
    print(title)
    # 检查列表是否有元素
    if next_url_list:
        next_url = next_url_list[0]  # 提取第一个元素（字符串）
        url = f'https://www.a897756d.cfd{next_url}'  # 正确拼接字符串
        print(f"下一章URL: {url}")
    else:
        print("未找到下一章链接，退出循环")
        break  # 退出循环或处理结束逻辑

    #print(datas)


    #with open('九星霸体决.txt', 'w',encoding='utf-8') as f:
    #    f.write(f"{title}\n\n{datas}\n\n")


