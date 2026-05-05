from interfaces import IBusinessLogicLayer, IDataAccessLayer
from db_models import Student, Specialization, Course, Week, Review, Subscription

class BusinessLogic(IBusinessLogicLayer):
    def __init__(self, dal: IDataAccessLayer):
        self.dal = dal

    def process_and_import(self, filepath: str):
        raw_data = self.dal.read_csv(filepath)
        if not raw_data:
            return

        students_cache = {}
        specs_cache = {}
        entities_to_save = []

        for row in raw_data:
            email = row['StudentEmail']
            if email not in students_cache:
                student = Student(name=row['StudentName'], email=email)
                students_cache[email] = student
                entities_to_save.append(student)
                
                sub = Subscription(
                    status=row['Status'],
                    subscription_type=row['SubscriptionType'],
                    monthly_fee=float(row['MonthlyFee']),
                    student=student
                )
                entities_to_save.append(sub)

    
            spec_title = row['SpecializationTitle']
            if spec_title not in specs_cache:
                spec = Specialization(title=spec_title)
                specs_cache[spec_title] = spec
                entities_to_save.append(spec)
            
            current_spec = specs_cache[spec_title]
            
            course_title = row['CourseTitle']
        
            current_course = next((c for c in current_spec.courses if c.title == course_title), None)
            if not current_course:
                current_course = Course(title=course_title, specialization=current_spec)
                current_spec.courses.append(current_course)
                entities_to_save.append(current_course)

        
            week = Week(
                week_number=int(row['WeekNumber']),
                deadline=row['Deadline'],
                course=current_course
            )
            entities_to_save.append(week)

    
            review = Review(
                rating=int(row['ReviewRating']),
                text=row['ReviewText'],
                student=students_cache[email],
                specialization=current_spec
            )
            entities_to_save.append(review)

    
        self.dal.save_entities(entities_to_save)
        print("-> Дані успішно оброблено та збережено в базу даних!")