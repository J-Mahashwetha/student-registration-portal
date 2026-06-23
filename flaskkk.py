from flask import *

app=Flask(__name__)

@app.route("/")
def one():
    return "welcome"
 
@app.route("/xx/<name>")
def two(name):
    return "name is %s" % name

@app.route("/yy/<int:age>")
def three(age):
    return "age is %d" % age

@app.route("/zz/<name>/<int:age>")
def four(nmae,age):
    return f'name'




if __name__=="__main__":
    app.run(debug=True,port=5000)