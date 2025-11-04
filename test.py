a=int(input("enter val of a:"))
b=int(input("enter val of b:"))
c=a+b
print("the sum",c)

a=int(input("enter value of first number:"))
b=int(input("enter value of 2nd number:"))
print("Select operations")
print("1.add")
print("2.subract")
print("3.multiply")
print("4.dicvide")

choice =input("Enter choice (1/2/3/4):")

if choice == '1':
    print("Result=",a+b)
elif choice == '2':
    print("Result =", a - b)
elif choice == '3':
    print("Result =", a * b)
elif choice == '4':
    if b != 0:
        print("Result =", a / b)
    else:
        print("Error: Division by zero!")
else:
    print("Invalid choice")
