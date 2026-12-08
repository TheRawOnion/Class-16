valid = False
try:
    while not valid:
        n = int(input("Enter a number: "))
        if n % 2 == 0:
            print("bye.")
        valid = True
except ValueError:
    print("Invalid.")