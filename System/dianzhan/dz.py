#http://localhost:5000/index进入网址
from flask import Flask, render_template,request

app = Flask(__name__)

data = [{'id': 0, 'name': '张园肖', 'num': 0},
        {'id': 1, 'name': '杨向前', 'num': 0},
        {'id': 2, 'name': '张兴阳', 'num': 0},
        {'id': 3, 'name': '闫世杰', 'num': 0},
        {'id': 4, 'name': '罗坤', 'num': 0}
        ]


@app.route('/index')
def index():
    return render_template('index.html', data=data)

@app.route('/dianzan')
def dianzan():
    id = request.args.get('id')
    print('想要给{id}点赞')
    data[int(id)]['num'] += 1
    return render_template('index.html',data=data)



app.run(debug=True)
