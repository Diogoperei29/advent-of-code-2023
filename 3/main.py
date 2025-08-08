def read_inputs():

    f = open("input.txt", "r")
    input_matrix = []
    for line in f.readlines():
        input_matrix_line = []
        for ch in line:
            if (ch != '\n'):
                input_matrix_line.append(ch)
        
        input_matrix.append(input_matrix_line)
    return input_matrix

def is_number(ch):
    if (ch >= '0' and ch <= '9'):
        return True
    return False

def is_symbol(ch):
    if (not is_number(ch)) and ch != '.':
        return True
    return False
    
def has_symbols_near(line_i, ch_i, input_matrix):
    # ↑
    if line_i > 0 and is_symbol(input_matrix[line_i-1][ch_i]):
        return True
    # ↗
    if line_i > 0 and ch_i < len(input_matrix[0])-1 and is_symbol(input_matrix[line_i-1][ch_i+1]):
        return True
    # →
    if ch_i < len(input_matrix[0])-1 and is_symbol(input_matrix[line_i][ch_i+1]):
        return True
    # ↘
    if line_i < len(input_matrix)-1 and ch_i < len(input_matrix[0])-1 and is_symbol(input_matrix[line_i+1][ch_i+1]):
        return True
    # ↓
    if line_i < len(input_matrix)-1 and is_symbol(input_matrix[line_i+1][ch_i]):
        return True
    # ↙
    if line_i < len(input_matrix)-1 and ch_i > 0 and is_symbol(input_matrix[line_i+1][ch_i-1]):
        return True
    # ←
    if ch_i > 0 and is_symbol(input_matrix[line_i][ch_i-1]):
        return True
    # ↖
    if line_i > 0 and ch_i > 0 and is_symbol(input_matrix[line_i-1][ch_i-1]):
        return True
    
    return False

def get_full_number_at(line_i, ch_i, input_matrix):
    max_len = len(input_matrix[0])-1
    min_i = ch_i
    while(min_i-1 >= 0 and is_number(input_matrix[line_i][min_i-1])):
        min_i -= 1
    max_i = ch_i
    while(max_i+1 <= max_len and is_number(input_matrix[line_i][max_i+1])):
        max_i += 1
    num = ""
    for ch in input_matrix[line_i][min_i:max_i+1]:
        num += ch
    return int(num)

def find_gear_ratio_at(line_i, ch_i, input_matrix):
    
    gear_ratio = 1
    pos_of_ratios = []
    
    # ↑
    if line_i > 0 and is_number(input_matrix[line_i-1][ch_i]):
        pos_of_ratios.append([line_i-1, ch_i])   
    else:
        # ↗
        if line_i > 0 and ch_i < len(input_matrix[0])-1 and is_number(input_matrix[line_i-1][ch_i+1]):
            pos_of_ratios.append([line_i-1, ch_i+1])
        # ↖
        if line_i > 0 and ch_i > 0 and is_number(input_matrix[line_i-1][ch_i-1]):
            pos_of_ratios.append([line_i-1, ch_i-1])
    # →
    if ch_i < len(input_matrix[0])-1 and is_number(input_matrix[line_i][ch_i+1]):
        pos_of_ratios.append([line_i, ch_i+1])
    # ←
    if ch_i > 0 and is_number(input_matrix[line_i][ch_i-1]):
        pos_of_ratios.append([line_i, ch_i-1])
    # ↓
    if line_i < len(input_matrix)-1 and is_number(input_matrix[line_i+1][ch_i]):
        pos_of_ratios.append([line_i+1, ch_i])
    else:     
        # ↙
        if line_i < len(input_matrix)-1 and ch_i > 0 and is_number(input_matrix[line_i+1][ch_i-1]):
            pos_of_ratios.append([line_i+1, ch_i-1])   
        # ↘
        if line_i < len(input_matrix)-1 and ch_i < len(input_matrix[0])-1 and is_number(input_matrix[line_i+1][ch_i+1]):
            pos_of_ratios.append([line_i+1, ch_i+1])
    
    if len(pos_of_ratios) > 1:
        for pos in pos_of_ratios:
            full_number = get_full_number_at(pos[0], pos[1], input_matrix)
            print("N: "+str(full_number), end=" ")
            gear_ratio *= full_number
        print()
    else:
        gear_ratio = 0
    
    return gear_ratio
    
input_matrix = read_inputs()

# Challenge 1

numbers_sum = 0

for line_i, matrix_line in enumerate(input_matrix):
    
    curr_number = ""
    found_symbol = False

    for ch_i, matrix_ch in enumerate(matrix_line):
        
        if is_number(matrix_ch) :
            curr_number += matrix_ch
            
            if not found_symbol and has_symbols_near(line_i, ch_i, input_matrix):
                found_symbol = True
            
        if not is_number(matrix_ch) or ch_i == len(matrix_line)-1:
                
            if found_symbol:
                numbers_sum += int(curr_number)
                
            curr_number = ""
            found_symbol = False
        
print (numbers_sum)
# 551094

# Challenge 2

numbers_sum = 0

for line_i, matrix_line in enumerate(input_matrix):
    
    print(line_i)

    for ch_i, matrix_ch in enumerate(matrix_line):
        
        num = 0

        if matrix_ch == '*':
            
            numbers_sum += find_gear_ratio_at(line_i,ch_i,input_matrix)
            
print (numbers_sum)

