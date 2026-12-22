from flask import Flask

app=Flask(__name__)

@app.route('/')
def hello():
    return "Home Page"


@app.route('/about')
def about():
    return "This is the about page"


@app.route('/contact')
def contact():
    return "This is the contact page"

@app.route('/user')
def user():
    return "This is the user page"

@app.route('/user/<name>')
def user_name(name):
    return f"Hello {name} "

@app.route('/user/<name>/<age>')
def user_name_age(name,age):
    return f"Hello {name} your age is {age}"

if __name__=='__main__':
    app.run(debug=True)