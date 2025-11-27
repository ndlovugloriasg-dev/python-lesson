num1 =float(input("enter first number:"))
num2 =float(input("enter second numbe:"))
# ask for operator
operator = input("choose an operator(+,-,*,/:)")
#perform operator
if operator =="+":
    result = num1 + num2
    print(f"{num1} + {num2} = {result}")
elif operator=="-":
    result = num1 - num2
    print(f"{num1}-{num2} = result")
elif operator=="*":
    result = num1 * num2
    print(f"{num1} *{num2} = {result}")
elif operator =="/":
    if num2!= 0 :
        result = num1 / num2
        print(f"{num1} / {num2} = {result}")
    else:
        print("error: invalid operator!")
        # run the calculate
