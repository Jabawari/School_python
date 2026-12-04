from collections import deque
movies = deque()
snacks = deque()

for nummier in range(1,3+1):
    movie = str(input("Enter movie "+str(nummier)+" of 3: "))
    movies.append(movie)

for nummiest in range(1,3+1):
    snack = str(input("Enter snack "+str(nummiest)+" of 3: "))
    snacks.append(snack)

print("Movies to watch are: "+str(movies))
print("Snack available are: "+str(snacks))

print("Press S each time you finish a snack.")

while(True):
    eating = input()
    if eating.lower() == 's':
        snacks.popleft()
        print(str(snacks))
        if not snacks:
            print("No more snacks")
            break
