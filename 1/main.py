
f = open("input.txt","r")

total_sum = 0

def find_number(line, isRev):
    
    rang = 1
    if (isRev):
        rang = range(len(line)-1, -1, -1) 
    else:
        rang = range(0, len(line)-1, 1)
    
    for i in rang:
        
        if line[i].isnumeric():
            return line[i]
        elif "one" in line[i:i+3]:
            return 1
        elif "two" in line[i:i+3]:
            return 2
        elif "three" in line[i:i+5]:
            return 3
        elif "four" in line[i:i+4]:
            return 4
        elif "five" in line[i:i+4]:
            return 5
        elif "six" in line[i:i+3]:
            return 6
        elif "seven" in line[i:i+5]:
            return 7
        elif "eight" in line[i:i+5]:
            return 8
        elif "nine" in line[i:i+4]:
            return 9

for line in f.readlines():
    
    first_digit = 0
    last_digit = 0
    
    first_digit = find_number(line, False)
    last_digit = find_number(line, True)

    total_sum += int(str(first_digit)+str(last_digit))
    
print( total_sum )
#55652


