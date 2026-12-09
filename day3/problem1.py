with open("input.txt") as file:
    array = file.readlines()

count = 0
for x in range(len(array)):
    for y in range(len(array[x])):
        if array[x][y]=="#":
            for z in range(len(array[x][y+1::])):
                if array[x][y+1+z]=="#":
                    try:
                        if array[x+z+1][y]=="#" and array[x+z+1][y+z+1]=="#":
                            count+=1
                    except IndexError:
                        pass
print(count)