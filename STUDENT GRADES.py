grades = {}

while True:
     print ("1 add / 2 view / 3 average / 4 exit")
     ch = input("Student name: ")
     grade  = float(input("Grade: "))
     grades[name] = grade

     if ch == '1':
        name = input("Student name: ")
        grade  = float(input("Grade: "))
        grades[name] = grade

     elif ch == '2':
         print(grades)

     elif ch == '3':
         if grades:
             print("Average grade:", sum(grades.values()) / len(grades))
         else:
             print("No grades available to calculate average.")

     elif ch == '4':
            break
     else:
         print("Invalid choice, please try again.")