try:
    num1, num2 = eval(input("Enter two numbers seperated by a comma: "))
    result = num1 / num2
    print("Result is:", result)
except ZeroDivisionError:
    print("Numbers cannot be divisible by 0!")
except SyntaxError:
    print("Your numbers have to be seperated by a comma like this. 1, 2")
except:
    print("Wrong input.")
else:
    print("No exceptions.")
finally:
    print("This will print no matter what.")