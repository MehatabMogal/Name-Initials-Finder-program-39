name = input("Enter your full name: ")
initials = "".join([n[0].upper() for n in name.split()])
print("Your initials are:", initials)