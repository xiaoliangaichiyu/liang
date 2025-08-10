import pandas as pd
#拿数据
data = pd.read_excel('xioahongshu.xlsx')
#定义数据
data['year']=data['爱好'].apply(lambda x:x.split('/')[0].strip())
data['yue']=data['爱好'].apply(lambda x:x.split('/')[1].strip())
data['ri']=data['爱好'].apply(lambda x:x.split('/')[2].strip())
#print(data)
#保存数据
writer = pd.ExcelWriter('bbb.xlsx')
#data.to_excel(writer,sheet_name='原始数据')

#print(data['year']=='a')
#print(data['year'].unique())
#for i in data['year'].unique():
#    print(i)
#根据年分割
#for i in data['year'].unique():
#    data[data['year']==i].to_excel(writer,sheet_name=i)
#writer.close()
type_lest = set(z for i in data['ri'] for z in i.split(','))
for ty in type_lest:
    data[data['ri'].str.contains(ty)].to_excel(writer, sheet_name=ty)
writer.close()




