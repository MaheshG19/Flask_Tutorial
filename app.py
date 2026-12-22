from flask import Flask
from uuid import UUID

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

@app.route('/user/<string:name>/<int:age>/<float:salary>')
def user_name_age_salary(name,age,salary):
    return f"Hello {name} your age is {age} and your salary is {salary}"

@app.route('/user/<path:files>')
def user_files(files):
    return f"hello {files}"

@app.route('/student/<uuid:id>')
def student_id(id):
    return str(id)

if __name__=='__main__':
    app.run(debug=True)