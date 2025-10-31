no=int(input("Enter the number:"))
if no>0:
    print("positive")
    if no%2==0:
        print("even")
    else:
        print("odd")
        
elif no<0:
    print("negative")
    if no%2==0:
        print("even")
    else:
        print("odd")
else:
    print("zero")
