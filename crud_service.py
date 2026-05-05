from db_models import Student

class StudentDAL:
    def __init__(self, session):
        self.session = session

    def get_all(self):
        return self.session.query(Student).order_by(Student.id.desc()).all()

    def get_by_id(self, student_id):
        return self.session.query(Student).get(student_id)

    def add(self, student):
        self.session.add(student)
        self.session.commit()

    def update(self):
        self.session.commit()

    def delete(self, student):
        self.session.delete(student)
        self.session.commit()

class StudentBLL:
    def __init__(self, dal: StudentDAL):
        self.dal = dal

    def get_all_students(self):
        return self.dal.get_all()

    def get_student(self, student_id):
        return self.dal.get_by_id(student_id)

    def create_student(self, name, email):
        if not name or not email:
            raise ValueError("Ім'я та email є обов'язковими")
        new_student = Student(name=name, email=email)
        self.dal.add(new_student)

    def update_student(self, student_id, name, email):
        student = self.dal.get_by_id(student_id)
        if student:
            student.name = name
            student.email = email
            self.dal.update()

    def delete_student(self, student_id):
        student = self.dal.get_by_id(student_id)
        if student:
            self.dal.delete(student)