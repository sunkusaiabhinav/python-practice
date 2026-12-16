
print("LIST")

students = ["Abhi", "Rahul", "Kiran", "Sai"]
print(students)
print(type(students))

students = ["Abhi", "Rahul", "Kiran"]
students.append("Arjun")
print(students)

marks = [75, 80, 65, 90]
marks[2] = 85
print(marks)


print("\nTUPLE")

employee = ("Abhi", 101, "Python Developer")
print(employee)
print(type(employee))

employee = ("Abhi", 101, "Bangalore", 750000)
print(employee[0])
print(employee[2])
print(employee[3])

numbers = (10, 20, 30, 20, 40, 20)
print(numbers.count(20))
print(numbers.index(30))


print("\nSTRING")

name = "Abhinav"
city = "Bangalore"
print(name)
print(city)
print(type(name))

company = "Accenture"
print(company[0])
print(company[3])
print(company[-1])

message = "python programming"
print(message.upper())
print(message.capitalize())
print(message.replace("python", "java"))


print("\nSET")

numbers = {10, 20, 30, 20, 10, 40}
print(numbers)

skills = {"Python", "SQL", "Docker"}
skills.add("MongoDB")
skills.remove("SQL")
print(skills)

backend_skills = {"Python", "SQL", "MongoDB"}
devops_skills = {"Docker", "SQL", "Linux"}
common_skills = backend_skills.intersection(devops_skills)
print(common_skills)


print("\nDICTIONARY")

employee = {
    "name": "Abhi",
    "age": 25,
    "role": "Python Developer",
    "location": "Bangalore"
}
print(employee)
print(employee["name"])
print(employee["role"])

employee = {
    "name": "Abhi",
    "role": "Python Developer"
}
employee["company"] = "Accenture"
employee["role"] = "Backend Developer"
print(employee)

student = {
    "name": "Rahul",
    "marks": 85,
    "subject": "Python"
}
print(student.keys())
print(student.values())
print(student.get("marks"))


print("\nBOOLEAN")

age = 25
is_adult = age >= 18
print(is_adult)
print(type(is_adult))

is_logged_in = True
print(is_logged_in)

if is_logged_in:
    print("User successfully logged in")

password = "python123"
confirm_password = "python123"
is_valid = password == confirm_password
print(is_valid)


print("\nAll examples completed")
