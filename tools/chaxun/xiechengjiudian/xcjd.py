import requests
from lxml import etree
import csv


list = []
f = open('./wj/data.csv', 'w', encoding='utf-8', newline='')
dictor = csv.DictWriter(f, fieldnames=[
    'title',
    'lodic',
    'jieshao',
    'pingfen'

])
dictor.writeheader()
a_url = 'https://hotels.ctrip.com/hotels/list?cityId=2&provinceId=0&districtId=0&countryId=1&cityName=&destName=%E4%B8%8A%E6%B5%B7&searchType=CT&optionId=2&checkin=2025-08-07&checkout=2025-08-08&crn=1&listFilters=29~1*29*1~2*2&locale=zh-CN&old=1'

headers = {
    'user-agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36 Edg/138.0.0.0',

    'referer': 'https://hotels.ctrip.com/hotels/list?cityId=2&provinceId=0&districtId=0&countryId=1&cityName=&destName=%E4%B8%8A%E6%B5%B7&searchType=CT&optionId=2&checkin=2025-08-07&checkout=2025-08-08&crn=1&listFilters=29~1*29*1~2*2&locale=zh-CN&old=1',
    'cookie':'UBT_VID=1754466664351.7e187KbbipKt; GUID=09031135111039822212; MKT_CKID=1754466665303.m3qp0.cw0x; _RSG=3zaG47yipd8JbxzLh3n3yA; _RDG=28e6b30614308725663f7f248dcc107774; _RGUID=89f3b3c1-c442-4f43-af03-c43ad5f7b953; MKT_Pagesource=PC; GUID=09031135111039822212; nfes_isSupportWebP=1; ibulocale=zh_cn; cookiePricesDisplayed=CNY; ibu_country=CN; ibu_hotel_search_crn_guest=%7B%22adult%22%3A2%2C%22children%22%3A0%2C%22ages%22%3A%22%22%2C%22crn%22%3A1%7D; nfes_isSupportWebP=1; cticket=A13014E248EBE31D63884454BE4CCEF7ED92FBCD3B4C27F4253629820D55743B; login_type=0; login_uid=26ACF099A3788C669C5170C3F06435092EAD8C1AC3A915DF10D577E73D166486; DUID=u=D08F6EB886689744DA41BDDE1E33F7E0&v=0; IsNonUser=F; AHeadUserInfo=VipGrade=0&VipGradeName=%C6%D5%CD%A8%BB%E1%D4%B1&UserName=&NoReadMessageCount=0; _udl=708D70C2B179E2F91CC5ED1C2CCE362D; Session=smartlinkcode=U130727&smartlinklanguage=zh&SmartLinkKeyWord=&SmartLinkQuary=&SmartLinkHost=; Union=AllianceID=4902&SID=130727&OUID=&createtime=1754564727&Expires=1755169526681; _RF1=1.80.197.196; ibu_hotel_search_date=%7B%22checkIn%22%3A%222025-08-07%22%2C%22checkOut%22%3A%222025-08-08%22%7D; ibu_hotel_search_target=%7B%22countryId%22%3A1%2C%22provinceId%22%3A-1%2C%22searchWord%22%3A%22%22%2C%22cityId%22%3A2%2C%22searchType%22%3A%22%22%2C%22searchValue%22%3A%22%22%7D; ibusite=CN; ibugroup=ctrip; _abtest_userid=913505ed-a3b8-482a-bfc0-f2fbfe37cdf5; intl_ht1=h4%3D2_766421; IBU_showtotalamt=2; ibulanguage=ZH-CN; _bfa=1.1754466664351.7e187KbbipKt.1.1754564765024.1754564786590.2.5.10650171194; _jzqco=%7C%7C%7C%7C%7C1.794717662.1754466665289.1754564765161.1754564789184.1754564765161.1754564789184.0.0.0.11.11'


}

resp = requests.get(url = a_url, headers=headers).text
e = etree.HTML(resp)

hoteid = e.xpath('//div/div[@class = "hotel-card"]/@id')
for i in hoteid:
    print(i)
    url = f'https://hotels.ctrip.com/hotels/detail/?cityEnName=Shanghai&cityId=2&hotelId={i}&checkIn=2025-08-07&checkOut=2025-08-08&adult=2&children=0&crn=1&ages=&curr=CNY&barcurr=CNY&masterhotelid_tracelogid=100053755-0a1c0204-487379-15142&detailFilters=17%7C1~17~1*29%7C1~29~1%7C2&hotelType=normal&isFirstEnterDetail=T'


    response = requests.get(url=url, headers=headers).text

    e = etree.HTML(response)
    title = e.xpath('//div/div/div[@class= "headInit_headInit-title__m3aAX"]/h1/text()')
    lodic = e.xpath('//div/div/div[@class= "headInit_headInit-address_position__OZU_R"]/span/text()')
    jieshao = e.xpath('//div/div/div[@class= "hotelDescription_hotelDescription-address__2tlm2"]/span/text()')
    pingfen = e.xpath('//div/div/div[@class= "reviewScores_reviewOverallScores-scoreBody__HlIBC"]/strong/text()')
    data = {
        'title':title,
         'lodic':lodic,
        'jieshao':jieshao,
        'pingfen':pingfen}
    list.append(data)
    dictor.writerow(data)




