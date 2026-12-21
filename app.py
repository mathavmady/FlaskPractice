from flask import Flask,render_template,url_for

app=Flask(__name__)

@app.route("/")
def show():
    print(__name__)
    return render_template("index.html")

@app.route("/about")
def about():
    return "About Page"

if __name__=="__main__":
    app.run()