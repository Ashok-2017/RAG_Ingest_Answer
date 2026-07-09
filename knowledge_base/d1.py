

students = {
     'student1': {"name":"Rohila", "age":25},
     'student2': {"name":"Vikram", "age":5}
}

for student_id,student_info in students.items():
    print(f"{student_id}:{student_info}")
    
    for key,value in student_info.items():
        print(f"{key}:{value}")
