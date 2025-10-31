TEMPERATURE=int(input("Enter the temperature:"))
if TEMPERATURE>70:
    print("HOT")
elif TEMPERATURE>40 and TEMPERATURE<=70:
    print("WARM")
elif TEMPERATURE>10 and TEMPERATURE<=40:
    print("COOL")
else:
    print("COLD")
