colour = input()
colour2 = input()

if colour == "red" and colour2 == "red":
    print("red")
elif colour == "blue" and colour2 == "blue":
    print("blue")
elif colour == "yellow" and colour2 == "yellow":
    print("yellow")
elif  colour == "yellow" and colour2 == "red" or colour == "red" and colour2 == "yellow":
    print("orange")   
elif colour == "yellow" and colour2 == "blue" or colour == "yellow" and colour2 == "blue":
    print("green")
elif colour == "red" and colour2 == "blue" or colour == "red" and colour2 == "blue":
    print("purple")
else:
    print("Put a colour!")