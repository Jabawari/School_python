import re
grimmy = {}
key = []  # list, to store and be able to call the user input elements.
value = []
print("Enter number (ex: 2009-2010) and Enter a name (ex: Jake)")

for kumala in range(1, 4):
    number = str(input("Enter student number " + str(kumala) + ": "))
    key.append(number)
    if re.match(r"[0-9]{4}-[0-9]{4}", number):  # re.match, so that the user needs to follow the input format.
        pass
    else:
        print("Error! wrong input!")
        break

    name = str(input("Enter first name " + str(kumala) + ": "))
    value.append(name)

grimmy = {key[0]:value[0],key[1]:value[1],key[2]:value[2]}
print("Student List:")
for x,y in grimmy.items():
    print(x, "- "+y)

del grimmy[key[2]]

nk = str(input("Enter student number: "))
nv = str(input("Enter first name: "))
grimmy [nk]= nv

print("Student List:")
for x,y in grimmy.items():
    print(x, "- "+y)
