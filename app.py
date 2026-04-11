from flask import Flask, render_template, request, redirect, url_for
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from db_models import Base
from crud_service import StudentDAL, StudentBLL

app = Flask(__name__)

engine = create_engine('sqlite:///coursera_app.db', echo=False)
Session = sessionmaker(bind=engine)
session = Session()

student_dal = StudentDAL(session)
student_bll = StudentBLL(student_dal)

@app.route('/')
def index():
    students = student_bll.get_all_students()
    return render_template('index.html', students=students)

@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        student_bll.create_student(name, email)
        return redirect(url_for('index')) 
    return render_template('add.html')

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    student = student_bll.get_student(id)
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        student_bll.update_student(id, name, email)
        return redirect(url_for('index'))
    return render_template('edit.html', student=student)

@app.route('/delete/<int:id>')
def delete(id):
    student_bll.delete_student(id)
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)