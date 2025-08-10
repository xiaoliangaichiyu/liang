from flask import Flask,render_template,request

app = Flask(__name__)

@app.route('/login')
def login():
    return render_template('login.html')

@app.route('/huode')
def huode():
    uname = request.args.get('uname')
    password = request.args.get('pwd')

    return f"欢迎登录！！{uname}"


app.run(debug=True)
