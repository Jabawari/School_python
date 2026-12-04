print("Catch and eat any of this fruits: ('apple', 'orange', 'mango', 'guava')")
nummy = int(input("How many would you like to catch? "))
print("Choose a fruit to catch. Press A, O, M, or G.")

basket = []

for i in range(1,nummy+1):
    prut = input(f"Fruit {i} of {nummy}:")

    if prut.upper() == "A":
        basket.append("apple")
    elif prut.upper() == "O":
        basket.append("orange")
    elif prut.upper() == "M":
        basket.append("mango")
    elif prut.upper() == "G":
        basket.append("guava")
    else:
        print("Error!!!!")

print("Your basket now has: "+str(basket))

while True:
    e = input("Press E to eat a fruit. ")
    if e == 'e':
        basket.pop()
        print("Fruit(s) in the basket: "+str(basket))
        if not basket:
            print("No more fruits")
            break
    else:
        print("Anep an, error nanaman!!!")
        break