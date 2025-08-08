def read_inputs():

    f = open("input.txt", "r")
    games = {}

    for line in f.readlines():

        
        linedata = line.split(":", 1)
        if len(linedata) <= 1:
            break
        # game id
        game_id = int(linedata[0].split(" ")[1] if linedata[0].split(" ")[1] != '' else linedata[0].split(" ")[2] if linedata[0].split(" ")[2] != '' else linedata[0].split(" ")[3])
        
        # sections
        game_winning_nums = []
        game_playing_nums = []
        game_linedata = linedata[1].split("|")
        
        game_winning_strs = game_linedata[0].split(" ")
        
        for tmp_str in game_winning_strs:
            
            if tmp_str != "":
                game_winning_nums.append(int(tmp_str))
        
        game_playing_strs = game_linedata[1].split(" ")
             
        for tmp_str in game_playing_strs:
            
            if tmp_str != "":
                game_playing_nums.append(int(tmp_str))
        
        games[game_id] = [game_winning_nums, game_playing_nums, 1]
        
    #print(games)
    return games
        
games = read_inputs()       
        
# Challenge 1

total_sum = 0

for game_id in games:
    
    curr_id_sum = 0

    for playing_num in games[game_id][1]:
        
        if playing_num in games[game_id][0]:
            #print("found " + str(playing_num))
            curr_id_sum = 1 if curr_id_sum == 0 else curr_id_sum*2
    
    total_sum += curr_id_sum
    
print("CH1: " + str(total_sum))
# 13    24175

# Challenge 2
total_sum = 0

for game_id in games:
    
    curr_id_found_cnt = 0

    for playing_num in games[game_id][1]:
        
        if playing_num in games[game_id][0]:
            curr_id_found_cnt += 1
    
    if curr_id_found_cnt != 0:
        
        for id in range(game_id+1, game_id+curr_id_found_cnt+1):
            games[id][2] += (1 * games[game_id][2])

#    print("game "+str(game_id)+": " +str(games[game_id][2]))

for game_id in games:
    
    total_sum += games[game_id][2]
       
print("CH2: " + str(total_sum))