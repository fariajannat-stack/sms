students_list=["Faria","Nusifa","Easha"]
student_info= ("sl01","nusifa@gmail.com","016773663553")
student = {"name":
        "department": "CSE",
        "marks": 85,
        }
department = {" CSE","EEE","BBA"}


def show_students():
    print("\nStudent Information")
    print("Data from Dictionary", student.keys())
    print("Data from Dictionary", student.values())
    print("Show ",student.get("name","Not Found"))

show_students()



