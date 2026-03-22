from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()

class Student(Base):
    __tablename__ = 'students'
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)
    
    reviews = relationship("Review", back_populates="student")
    subscriptions = relationship("Subscription", back_populates="student")

class Specialization(Base):
    __tablename__ = 'specializations'
    id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String, unique=True, nullable=False)
    
    courses = relationship("Course", back_populates="specialization")
    reviews = relationship("Review", back_populates="specialization")

class Course(Base):
    __tablename__ = 'courses'
    id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String, nullable=False)
    specialization_id = Column(Integer, ForeignKey('specializations.id'))
    
    specialization = relationship("Specialization", back_populates="courses")
    weeks = relationship("Week", back_populates="course")

class Week(Base):
    __tablename__ = 'weeks'
    id = Column(Integer, primary_key=True, autoincrement=True)
    week_number = Column(Integer, nullable=False)
    deadline = Column(String, nullable=False) 
    course_id = Column(Integer, ForeignKey('courses.id'))
    
    course = relationship("Course", back_populates="weeks")

class Review(Base):
    __tablename__ = 'reviews'
    id = Column(Integer, primary_key=True, autoincrement=True)
    rating = Column(Integer, nullable=False)
    text = Column(String)
    
    student_id = Column(Integer, ForeignKey('students.id'))
    specialization_id = Column(Integer, ForeignKey('specializations.id'))
    
    student = relationship("Student", back_populates="reviews")
    specialization = relationship("Specialization", back_populates="reviews")

class Subscription(Base):
    __tablename__ = 'subscriptions'
    id = Column(Integer, primary_key=True, autoincrement=True)
    status = Column(String, nullable=False)
    subscription_type = Column(String, nullable=False) 
    monthly_fee = Column(Float, nullable=True)
    
    student_id = Column(Integer, ForeignKey('students.id'))
    student = relationship("Student", back_populates="subscriptions")