with open("input.txt") as f:
    file=f.readlines()
counts = {
    "r":0,
    "o":0,
    "y":0,
    "g":0,
    "b":0,
    "v":0
}
colours = {
    "r":0,
    "o":1,
    "y":2,
    "g":3,
    "b":4,
    "v":5
}
next = {
    "r":"v",
    "o":"r",
    "y":"o",
    "g":"y",
    "b":"g",
    "v":"b"
}
for i in range(len(file)):
    for x in file[i].strip():
        counts[x]+=1
    current = "r"
    prev = "r"
    total=0
    # 6 12 16 22 26 32
    # 6 11 17 23 28 33
    # 6 11 15 20 26 32 37 43 49 55
    while True:
        end = True
        for x in counts:
            if counts[x]>0:
                end = False
                break
        if end:
            break

        if counts[current]>0:
            total+=6
            counts[current]-=1
            prev = current
        else:
            current = next[current]
            total-=1
    print(total)