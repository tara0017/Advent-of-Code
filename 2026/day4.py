#day 4

def seq_match(x, length):
    seq = length * ['?']

    x_index = 0
    #loop through length of x
    while x_index < len(x):
        
        #loop through each character in seq
        for seq_ind in range(0, length):
            if x_index + seq_ind >= len(x):
                break
            
            #if seq char is '?'
            if seq[seq_ind] == '?':
                seq[seq_ind] = x[x_index + seq_ind]

            #seq char is not '?' and x char is '?'
            elif x[x_index + seq_ind] == '?':
                continue
            
            #neither is '?' and not a match
            elif seq[seq_ind] != x[x_index + seq_ind]:
                return False

        #update index
        x_index += length

    return True



    
def get_len_short_seq(x):
    #get the minimum number of characters in sequence
    chars = set()
    for i in x:
        if i != '?':
            chars.add(i)

    # 1 or 0 unique characters and the rest '?'
    if len(chars) <= 1:
        return 1
    
    #loop through lengths of seq from min to length 
    for length in range(len(chars), len(x)):
        #check for match
        if seq_match(x, length):
            return length
        
    #return length of sequence
    return len(x)



full_barcode = ''
total_len = 0

f = open('day4.txt','r')
for x in f:
    x = x.strip()
    total_len += get_len_short_seq(x)
    full_barcode += x

    
print('part 1 ', total_len)

print('Part 2 ', get_len_short_seq(full_barcode))
