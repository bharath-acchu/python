print('\n\t\t\t SIMPLE CALCULATOR\n')
while True:
    print('which operation you want to ?\n')
    print('1.addition\n2.subtraction\n3.multiplication\n4.division\n')
    ch=int(input('ENTER YOUR CHOICE\n'))
    a=float(input("Enter first number\n"))
    b=float(input("Enter second number\n"))
    
    if ch in [str(a) for a in range(1,5)]:
        try:
            result = [a+b, a-b, a*b, a/b][int(ch)]
        except:
            print("divide by zero is not allowed")
        print(f"ans={result}")
    else:
        print("improper choice\n")
