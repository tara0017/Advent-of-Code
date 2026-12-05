# day 1
import math

d = dict()

f = open('day1.txt','r')
for x in f:
    x = x.strip()
    #print(x)
    if x in d:
        d[x] += 1
    else:
        d[x] = 1

three_most_common = [(0,0), (0,0), (0,0)]
three_least_common = [(0,math.inf), (0,math.inf), (0,math.inf)]
for k,v in d.items():
    # print(k,v)
    if v > three_most_common[0][1]:
        three_most_common.insert(0,(k,v))
        three_most_common.pop()
    elif v > three_most_common[1][1]:
        three_most_common.insert(1,(k,v))
        three_most_common.pop()
    elif v > three_most_common[2][1]:
        three_most_common.insert(2,(k,v))
        three_most_common.pop()            
    
    if v < three_least_common[0][1]:
        three_least_common.insert(0,(k,v))
        three_least_common.pop()
    elif v < three_least_common[1][1]:
        three_least_common.insert(1,(k,v))
        three_least_common.pop()
    elif v < three_least_common[2][1]:
        three_least_common.insert(2,(k,v))
        three_least_common.pop() 


print(three_most_common)
ans = int(three_most_common[0][0]) * int(three_most_common[1][0]) * int(three_most_common[2][0])
print("Part 1: ", ans)

print(three_least_common)
ans2 = int(three_least_common[0][0]) * int(three_least_common[1][0]) * int(three_least_common[2][0])
print("Part 2: ", ans2)
