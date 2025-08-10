#http://localhost:5000/index进入网址
from flask import Flask, render_template
from random import randint

app = Flask(__name__)
hero = ['杨向前', '张园肖', '张兴阳', '闫世杰']

@app.route('/index')
def index():
    return render_template('index.html',hero=hero)

@app.route('/choujiang')
def choujiang():
    num = randint(0,len(hero)-1)
    return render_template('index.html', hero=hero,h=hero[num])



app.run(debug=True)
