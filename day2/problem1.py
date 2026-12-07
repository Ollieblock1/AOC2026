with open("input.txt") as f:
    file=f.readline()

colours = {
    "r":0,
    "o":1,
    "y":2,
    "g":3,
    "b":4,
    "v":5
}

current = "r"
total=0
for x in range(len(file)):
    try:
        next = file[x]
        dif = colours[next]-colours[current]
        if dif<=0:
            dif+=6
        total+=dif
    except:
        pass
    current = file[x]
print(total)