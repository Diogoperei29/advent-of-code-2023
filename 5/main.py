def read_inputs():

    f = open("input.txt", "r")
    curr_section = 0
    conv_data_stack = []
    all_data = {}
    
    for line in f.readlines():
        if '\n' == line:
            continue
        
        if line[0] < '0' or line[0] > '9':
            
            if "seeds:" in line:
                seeds_data = []
                for seeds_data_i in line.split(":")[1].split(" "):
                    if seeds_data_i != '':
                        seeds_data.append(int(seeds_data_i))
                        
                all_data[curr_section] = seeds_data
                  
            else:
                if curr_section != 0:
                    all_data[curr_section] = conv_data_stack 
                    conv_data_stack = []
                curr_section += 1
            
        else :
            conv_data_int = []
            
            for conv_data_str in line.split(" "):
                conv_data_int.append(int(conv_data_str))
             
            conv_data_stack.append(conv_data_int)
                      
    all_data[curr_section] = conv_data_stack   
            
            
    return all_data   
        
        
conv_data = read_inputs()
#print(conv_data)

# Challenge 1
result_min = 999999999999999

for seed in conv_data[0]: 
    
    curr_seed = seed
    
    for conv_i in conv_data:
        
        if (conv_i == 0):
            continue
        
        for conv in conv_data[conv_i]:
            if curr_seed >= conv[1] and curr_seed < conv[1] + conv[2]:
                curr_seed = conv[0] + curr_seed - conv[1]
                break
    
    if (result_min > curr_seed):
        result_min = curr_seed           
   #print("from " + str(seed) + " to " + str(curr_seed))

print("CH1: " + str(result_min))       

# Challenge 2
result_min = 999999999999999

i = 0
seed_packs = []
seed_pack = []
for seed in conv_data[0]:
    seed_pack.append(seed)
    
    if i%2 != 0:
        seed_packs.append(seed_pack)
        seed_pack = []
    
    i += 1

for seed in seed_packs:
    
    tmp_seed_pack = []
    tmp_seed_pack.append(seed) # [[79, 14]]
    
    for conv_i in conv_data:
        
        if (conv_i == 0):
            continue  
        
        for conv in conv_data[conv_i]:
            
            # DIVIDE ALL SEED PACKS SO THEY DONT GET DIVIDED IN CONVERSION
            from_index_start = conv[1]
            to_index_start = conv[0]
            length_index = conv[2]
            conversion_top = from_index_start + length_index - 1
            
            has_unverified_seeds = True
            
            while (has_unverified_seeds):
                
                for sd in tmp_seed_pack:
                
                    has_unverified_seeds = False
                    seed_copy = sd
                    seed_copy_top = seed_copy[0] + seed_copy[1] - 1
                    
                    # Clip From Bellow
                    if sd[0] < from_index_start and seed_copy_top >= from_index_start and seed_copy_top < conversion_top:
                        tmp_seed_pack.remove(sd)
                        tmp_seed_pack.append([seed_copy[0], from_index_start - seed_copy[0]])
                        tmp_seed_pack.append([from_index_start, seed_copy_top - from_index_start + 1])
                        has_unverified_seeds = True
                        break
                        
                    # Outside Conversion
                    if sd[0] < from_index_start and seed_copy_top >= from_index_start + length_index:
                        tmp_seed_pack.remove(sd)
                        tmp_seed_pack.append([seed_copy[0], from_index_start - seed_copy[0]])
                        tmp_seed_pack.append([from_index_start, length_index])
                        tmp_seed_pack.append([from_index_start + length_index, seed_copy_top - conversion_top])
                        has_unverified_seeds = True
                        break
                    
                    # Clip from Above
                    if sd[0] >= from_index_start and sd[0] < conversion_top and seed_copy_top >= from_index_start + length_index:
                        tmp_seed_pack.remove(sd)
                        tmp_seed_pack.append([seed_copy[0], conversion_top - seed_copy[0] + 1])
                        tmp_seed_pack.append([from_index_start + length_index, seed_copy_top - conversion_top])
                        has_unverified_seeds = True
                        break

            converted_seed_pack = []
            # FINALLY CONVERT SEED PACKS
            for pack in tmp_seed_pack:
                converted = False
                for conv in conv_data[conv_i]:
                    
                    from_index_start = conv[1]
                    to_index_start = conv[0]
                    length_index = conv[2]
                    
                    if pack[0] >= from_index_start and pack[0] < from_index_start + length_index:
                        converted_seed_pack.append([to_index_start + pack[0] - from_index_start, pack[1]])
                        converted = True
                        break
                if not converted:
                    converted_seed_pack.append([pack[0], pack[1]])
                    
        #print(conv_i, end=" ")    
        #print ("from ", end="")
        #print (seed, end="")
        #print (" to ", end="")
        #print(tmp_seed_pack, end="")     
        #print(" const: ", end="")
        #print(converted_seed_pack)
        tmp_seed_pack = converted_seed_pack                     
    
    for seed_final in tmp_seed_pack:
        if (result_min > seed_final[0]):
            result_min = seed_final[0]           

print("CH2: " + str(result_min))
# 20358599