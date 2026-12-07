input1 = [
    57,
    57,
    55,
    57,
    76,
    78,
    57,
    45,
    43,
    78,
    43,
    76,
    43,
    78,
    57,
    45,
    57,
    76,
    43,
    43,
    76,
]


count = {}

with open("day1Data.txt", "r") as file:
    lines = file.readlines()

for line in lines:
    line_safe = line.strip()
    if line_safe not in count.keys():
        count[line_safe] = 1
    else:
        count[line_safe] += 1

sort = dict(sorted(count.items(), key=lambda item: item[1]))
extracted = list(sort.keys())

print(sort)
print("PART1: ", int(extracted[-1])*int(extracted[-2])*int(extracted[-3]))
print("PART2: ", int(extracted[0])*int(extracted[1])*int(extracted[2]))
