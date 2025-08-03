h = float(input("enter a height "))
w = float(input("enter a weight "))
bmi = w / (h*h)
print("bmi")
if bmi <= 18.4:
    print("you are under weight")
elif bmi <= 24.9:
    print("you are healthy")
elif bmi <= 29.9:
    print("you are overweight")
else:
    print("invalid input")    