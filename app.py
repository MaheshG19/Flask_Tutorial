from flask import Flask

app=Flask(__name__)

@app.route('/')
def hello():
    return "hello World"

@app.route('/about')
def about():
    return "This is about page"

@app.route('/contact')
def contact():
    return "This is contact page"

@app.route('/services')
def services():
    return "This is services page"



if __name__=='__main__':
    app.run(debug=True)