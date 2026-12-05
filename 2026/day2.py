# day 2

f = open('day2.txt','r')
for x in f:
    program = 'r' + x

"""
program = 'rvbgyor '
print(program)
"""

#get distance from/to each color
distance = dict()

colors = 'roygbvroygbv'
for i in range(6):
    start = colors[i]
    for j in range (i+1, i+7):
        end = colors[j]
        distance[(start, end)] = j - i


#add distances in program
total = 0

for i in range(len(program) - 2):
    pair = (program[i], program[i+1])
    #print(pair, distance[pair])
    
    total += distance[pair]

print('Distance = ', total)


#part 2
r = program.count('r')
o = program.count('o')
y = program.count('y')
g = program.count('g')
b = program.count('b')
v = program.count('v')

#print(r, o, y, g, b, v)
total2 = (6*(r-1) + 5 + 6* (v-1) + 4 + 6* (g-1) + 5 + 6* (y-1) + 5 + 6* (o - 1))
print('Distance2 = ', total2)
