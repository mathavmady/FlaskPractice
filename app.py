from flask import Flask,render_template,url_for,request

app=Flask(__name__)

@app.route("/")
def show():
    print(__name__)
    return render_template("index.html")

@app.route("/about/<int:age>")
def about(age):
    return f"About page-{age}"

@app.route("/contact")
def contact():
    name=request.args.get("name")
    age=request.args.get("age")
    return f"Contact Name: {name},Age: {age}"

if __name__=="__main__":
    app.run()