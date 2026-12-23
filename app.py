from flask import Flask,render_template,url_for,request,redirect
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
app=Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///student.db'

db = SQLAlchemy(app)
migrate = Migrate(app, db)
class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    age=db.Column(db.Integer)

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
    return render_template("contact.html",name=name,age=int(age))

@app.route("/add" , methods=["GET","POST"])
def add():
    if request.method=="POST":
        name=request.form.get("name")
        age=request.form.get("age")
        student=Student(name=name,age=int(age))
        db.session.add(student)
        db.session.commit()
        return redirect(url_for('details'))
    return render_template('add.html')

@app.route("/details")
def details():
    all_details=Student.query.all()
    detail_age=db.session.execute(db.select(Student).where(Student.age==21)).scalars().all()
    return render_template('details.html',details=all_details,age=detail_age)

@app.route("/details/edit/<int:id>",methods=["GET","POST"])
def update(id):
    data=db.session.get(Student,id)
    if data is None:
        return "Student not found", 404
    if request.method=="POST":
        data.name=request.form['name']
        data.age=int(request.form['age'])
        db.session.commit()
        return redirect(url_for('details'))
    return render_template("edit.html" ,detail=data)
@app.route("/details/delete/<int:id>")
def delete(id):
   data= db.session.get(Student,id)
   db.session.delete(data)
   db.session.commit()
   return redirect(url_for('details'))

if __name__=="__main__":
    app.run(debug=True)