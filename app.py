from flask import Flask,render_template,url_for,request

app=Flask(__name__)

@app.route("/")
def home():
    print(__name__)
    return render_template("index.html",language="html",backend="flask")

@app.route("/about/<int:age>")
def about(age):
    return render_template('about.html')

@app.route("/contact")
def contact():
    name=request.args.get("name")
    age=request.args.get("age")
    return render_template("contact.html",name=name,age=age)

if __name__=="__main__":
    app.run(debug=True)