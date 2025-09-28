try:
    age = int(input("Enter your age: "))

    if age <= 0:
        print("Error: Age must be a positive number")
    else:
        if age % 2 == 0:
            print("Your age is an even number")
        else:
            print("Your age is an odd number")

except ValueError:
    print("Error: Please enter a valid nuber for age")