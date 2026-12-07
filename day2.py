
with open("day2Data.txt", "r") as f:
    data = f.readline()


field = "roygbvroygbv"
currentPos = 0

distance = 0
for i in data:
    currentPos += 1
    distance += 1
    if currentPos == len(field):
        field += "roygbv"
    while field[currentPos] != i:       
        currentPos += 1
        distance += 1
        
        if currentPos == len(field):
            field += "roygbv"

print("PART1: ", distance)
print("PART2: ", distance)