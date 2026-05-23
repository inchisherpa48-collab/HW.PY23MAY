# 1. Student name to email dictionary
students = {
    "Ram": "ram@gmail.com",
    "Sita": "sita@gmail.com",
    "Laxman": "laxman@gmail.com"
}

name = input("Enter student name: ")

if name in students:
    print("Email:", students[name])
else:
    print("contact not found")



 # 2. Find unbought shopping items

shopping_list = {"Milk", "Bread", "Eggs"}
bought = {"Bread", "Eggs"}

remaining = shopping_list - bought

if remaining:
    print("Items not bought:", remaining)
else:
    print("Shopping complete")




 # 3. Add a new student if not already present

class_list = ["ram", "sita", "laxman"]

new_student = input("Enter new student name: ").lower()

if new_student not in class_list:
    class_list.append(new_student)
    print("Student added successfully")
else:
    print("Student already present")

print(class_list)



# 4. Count votes for Blue

votes = ["Blue", "Red", "Blue", "Green", "Blue"]

count_blue = votes.count("Blue")

if count_blue >= 3:
    print("Blue wins")
else:
    print("Blue did not win")



 # 5. Check student grade using dictionary

grades = {"Ram": 92, "Sita": 88}

student = input("Enter student name: ")

if student in grades:
    print("Grade:", grades[student])
else:
    print("Grade not available")



 # 6. Check applicant qualification

applicant = {
    "name": "Priya",
    "skills": ["Java", "SQL"],
    "experience_years": 1
}

required_skills = {"Python", "Java"}

skill_match = any(skill in required_skills for skill in applicant["skills"])

if skill_match and applicant["experience_years"] >= 2:
    print("Priya qualifies")
else:
    print("Priya does not qualify")



# 7. Airline cabin baggage check

banned_items = {"scissors", "knife", "lighter"}

weight = float(input("Enter baggage weight: "))
item = input("Enter item name: ").lower()

if weight <= 7 and item not in banned_items:
    print("Bag allowed")
else:
    print("Bag not allowed")




# 8. Change Shyam salary to 8500

sample_dict = {
    'emp1': {'name': 'Jhon', 'salary': 7500},
    'emp2': {'name': 'Emma', 'salary': 8000},
    'emp3': {'name': 'Shyam', 'salary': 500}
}

sample_dict['emp3']['salary'] = 8500

print(sample_dict)




# 9. Check if Ram and Laxman have common items

ram_items = {"book", "pen", "bag"}
laxman_items = {"bottle", "pen", "shoes"}

common = ram_items & laxman_items

if len(common) == 0:
    print("they picked completely different items")
else:
    print("they have some common items")




# 10. Access token validation program

# Data Initialization
my_list = [10, 20, 30]
my_tuple = (10, 20, 30)
my_set = {5, 15, 25}
my_dict = {'a': 1, 'b': 2, 'c': 3}

val = 20

# Step 1: Universal Validity Check
if val in my_list and val in my_tuple:

    # Step 2 & 3: Zone & Revocation Check
    if 'b' in my_dict and val not in my_set:
        print("Path A")
    else:
        print("Path B")

else:
    print("Path C")



#11. Handle duplicate keys
data = {'a': 10, 'b': 20, 'a': 30}

print(data)



#12 Python dictionary key types
* 10.5
* (1,2,3)
* [1,2,3]
* 'key'




# 13. Output of the following code

d = {'val': 10}

if d.get('score'):
    print('Found')
else:
    print('Not Found')



# 14. Result of len(set(items))

items = [10, 10, 20]

print(len(set(items)))



# 15. Correct way to add 40 to a set

my_set = {10, 20, 30}

my_set.add(40)

print(my_set)




# 16. Menu price checker

menu = {
    "Pizza": 15,
    "Burger": 10,
    "Salad": 8
}
order = "Pizza"

if order in menu:
    print("Price:", menu[order])
else:
    print("item not found")



 # 17. Add pass/review status based on score

student_data = {"name": "Sam", "score": 85}

if student_data["score"] >= 80:
    student_data["status"] = "Pass"
else:
    student_data["status"] = "Review"

print(student_data)



# 18. Login verification program

database = {
    "admin": "1234",
    "user": "abcd"
}

user_input = "admin"
user_pass = "1234"

if user_input in database and database[user_input] == user_pass:
    print("Login Successful")
else:
    print("Login Failed")




 # 19. Email blacklist checker

emails = ['ram123@gmail.com', 'hari77@gmail.com']
blacklisted_emails = {'hari77@gmail.com'}

current_email = 'hari77@test.com'

if current_email in emails and current_email not in blacklisted_emails:
    print("Email Sent")
else:
    print("Blocked")




  # 20. Inventory stock checker

inventory = {'A1': 50, 'B2': 0, 'C3': 10}
restricted_zones = {'B2', 'Z9'}
target = 'B2'

if target in inventory:
    if target not in restricted_zones and inventory[target] > 0:
        print("dispatch item")
    else:
        print("stock error")
else:
    print("invalid zone")     




# 21  Create a set called valid_courses and a list called hs_grades
valid_courses = {"python", "robotics", "java"}
hs_grades = [9, 10, 11, 12]

# 2. Capture and Store Data using input()
name = input("Enter student's name: ")
course = input("Enter course: ")
grade = int(input("Enter grade (as an integer): "))

# Store these three values inside a single Dictionary
student_records = {"name": name, "course": course, "grade": grade}

# 3. Use if-else statements to evaluate data in the exact order specified
# Extract values from the dictionary for evaluation
s_name = student_records["name"]
s_course = student_records["course"]
s_grade = student_records["grade"]

# Requirement 1: Check if the requested course exists in the valid_courses set
if s_course not in valid_courses:
    print(f"{s_name} selected an invalid course.")

else:
    # Requirement 2: If the course is valid, check if the student's grade is within the hs_grades list
    if s_grade not in hs_grades:
        if s_grade < 9:
            print("grade too low")
        elif s_grade > 12:
            print("grade too high")

    else:
        # Requirement 3: If they pass both checks, apply the robotics rule
        if s_course == "robotics" and s_grade == 9:
            # If they fail the robotics rule
            print(f"{s_name} is not eligible for {s_course} grade too low")
        else:
            # If they pass all rules
            print(f"{s_name} is approved for {s_course}")