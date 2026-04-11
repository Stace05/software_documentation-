import csv
import random
from datetime import datetime, timedelta

def generate_csv_file(filename='data.csv', num_rows=1000):
    specializations = ["Python", "Data Science", "Clouds"]
    courses_map = {
        "Python": ["Intro to Python", "Data Structures"],
        "Data Science": ["Machine Learning", "Data Analysis"],
        "Clouds": ["Docker Basics", "AWS Cloud"]
    }
    
    with open(filename, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow([
            "StudentName", "StudentEmail", "SpecializationTitle", "CourseTitle", 
            "WeekNumber", "Deadline", "ReviewRating", "ReviewText", 
            "SubscriptionType", "Status", "MonthlyFee"
        ])
        
        for i in range(1, num_rows + 1):
            name = f"Student_{i}"
            email = f"student{i}@university.edu"
            spec = random.choice(specializations)
            course = random.choice(courses_map[spec])
            week_num = random.randint(1, 6)
            deadline = (datetime.now() + timedelta(days=random.randint(5, 30))).strftime("%Y-%m-%d")
            rating = random.randint(1, 5)
            review = f"Review for {spec} #{i}"
            
            sub_type = random.choice(["Audit", "Paid"])
            status = random.choice(["Active", "Expired"])
            fee = 49.99 if sub_type == "Paid" else 0.0
            
            writer.writerow([name, email, spec, course, week_num, deadline, rating, review, sub_type, status, fee])
            
    print(f"-> File {filename} generated successfully ({num_rows} rows).")