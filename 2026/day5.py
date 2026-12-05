#day 5
import itertools 
def append(value, x):
    return 10 * value + x

def multiply(value, x):
    return value * x

def divide(value, x):
    return value // x

def repl(value, a, b):  
    s = str(value)
    s = s.replace(str(a), str(b))
    return int(s)

def octal(value):
    oc = oct(value)
    return int(oc[2:])

def bksp(value):
    return value // 10



buttons = []
f = open('day5.txt','r')
for x in f:
    x = x.strip()
    x = x.replace('[','')
    x = x.replace(']','')
    buttons = x.split()


# Part 1
s = set()
s.add(0)

for num in range (1, 4):
    perms = (itertools.product(buttons, repeat=num))

    for instr in perms:
        value = 0
        
        for command in instr:
            if '*' in command:
                value = multiply(value, int(command[1]))
            elif '/' in command:
                value = divide(value, int(command[1]))
            elif '>' in command:
                value = repl(value, int(command[0]), int(command[-1]))
            elif 'oct' in command:
                value = octal(value)
            elif 'bksp' in command:
                value = bksp(value)
            else:
                value = append(value, int(command[0]))

        s.add(value)

print('Part 1: ', sum(s))



# Part 2

s = set()
s.add(0)
new_values_in_s = set()
new_values_in_s.add(0)

#while new_values_in_s is not empty
while len(new_values_in_s) > 0:
    #pop a new value
    nv = new_values_in_s.pop()

    
    #for each command in buttons
    for command in buttons:
        #apply command and get new value
        if '*' in command:
            temp = multiply(nv, int(command[1]))
        elif '/' in command:
            temp = divide(nv, int(command[1]))
        elif '>' in command:
            temp = repl(nv, int(command[0]), int(command[-1]))
        elif 'oct' in command:
            temp = octal(nv)
        elif 'bksp' in command:
            temp = bksp(nv)
        else:
            temp = append(nv, int(command[0]))

        #add if it is a new value
        if temp not in s and temp < 10000:
            s.add(temp)
            new_values_in_s.add(temp)
    
print('Part 2: ', sum(s))





