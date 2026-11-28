students = {}
pass_count = 0
fail_count = 0
while True :
    name = input("enter student name or (type 'done') ")

    if name.lower() == "done": break

    score_input = input("Enter score out of 100:")

    try: 
        score = float(score_input)

        if score < 0 or score > 100:
            print("Score must be between 0 and 100.")

            continue

        if score >= 90:
           grade = "A" 
        elif score >= 75:
           grade = "B"
        elif score >= 60:
           grade = "C"
        elif score >= 40:
           grade = "D"
        else:
           grade = "Fail"

        students[name] = (score, grade)

        if grade == "Fail":
           fail_count += 1
        else:
           pass_count += 1   

    except ValueError: 
       print("Please enter a valid number")
    
if len(students) == 0:
   print("No student data recorded.")

else:
   print("\n--Student Report---")

   for name, data in students.items():
      score, grade = data 
      print(f"{name} scored {score} -> Grade {grade}")

print(f"\nTotal Passed: {pass_count}")
print(f"Total Failed:{fail_count}")

    
#although it sucks, it's fun to create something under your own control. :)
     

    
