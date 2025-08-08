
def read_data():
    
    f = open("input.txt", "r")
    games = {}

    for line in f.readlines():
        
        game_linedata = line.split(":", 1)
        game_id = int(game_linedata[0].split(" ")[1])
        sections = []
        sections_linedata = game_linedata[1].split(";")
        
        for section_linedata in sections_linedata:
            
            section = {
                "blue": 0,
                "green": 0,
                "red": 0
            }
            
            for subsection_linedata in section_linedata.split(","):
                
                section[subsection_linedata.split(" ")[2].split("\n",2)[0]] = int(subsection_linedata.split(" ")[1])
            
            sections.append(section)   
            
        games[game_id] = sections
        
    #print(games)
    return games


# Tests / Challenge

games = read_data()

# First Challenge
passed_id_sum = 0

for game_id in games:
    
    failed_id = False
    
    for section in games[game_id]:
        
        if section["red"] > 12 or section["green"] > 13 or section["blue"] > 14:
            failed_id = True
            break
        
    if not failed_id:
        passed_id_sum += game_id
        
print("CH1: "+str(passed_id_sum))

# Second Challenge
powers_sum = 0

for game_id in games:
    
    failed_id = False
    
    max_red = 0
    max_blue = 0
    max_green = 0
    
    for section in games[game_id]:
        
        if section["red"] > max_red:
            max_red = section["red"]
        
        if section["blue"] > max_blue:
            max_blue = section["blue"]
            
        if section["green"] > max_green:
            max_green = section["green"]
            
    powers_sum += (max_red*max_blue*max_green)
        
print("CH2: "+str(powers_sum))