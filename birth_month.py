group1 = set()
group2 = set()
self = set()

print("Enter six (6) birth months ")

for i in range(1,4):
    G1 = str(input("Enter birth month "+str(i)+": "))
    group1.add(G1.upper())

for e in range(1,4):
    G2 = str(input("enter birth month "+str(e)+": "))
    group2.add(G2.upper())        # I used upper() so that even when the input month is "may" and "MAY", the two input will still match.

print("Group 1: "+str(group1))
print("Group 2: "+str(group2))

Ore = str(input("Enter your birth month: "))
self.add(Ore.upper())

print("Union: "+str(group1 | group2))
print("intersection: "+str(group1 & group2))
print("Difference: "+str(group1 - group2))


if self.issubset(group1 | group2):
    print("You have the same birth month with your classmate!")
else:
    print("No birth month match.")

