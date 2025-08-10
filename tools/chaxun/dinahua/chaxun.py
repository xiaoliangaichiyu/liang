import requests
from lxml import etree
from flask import Flask, render_template, request

app = Flask(__name__)


@app.route('/index')
def index():
    return render_template('index.html')


@app.route('/search_phone')
def search_phone():
    phone = request.args.get('phone')
    data = get_mobile(phone)
    return '<br/>'.join(data)


def get_mobile(phone):
    #伪装
    url = f'https://www.ip138.com/mobile.asp?mobile={phone}&action=mobile'
    #找到标头
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36 Edg/138.0.0.0'}
    #发送请求
    resp = requests.get(url, headers=headers)
    resp.encoding = 'utf-8'
    #解析数据
    e = etree.HTML(resp.text)
    datas = e.xpath('//tr/td[2]/a/text()')
    data = e.xpath('//tr/td[2]/span/text()')

    #解析响应
    return datas + data


app.run(debug=True)

# 测吉凶()
#陕西 商洛
#中国电信
#0914726000
