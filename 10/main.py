import sys
import re
import collections
import math

sys.setrecursionlimit(999999)

f = open("input.txt").read().strip()

f = f.replace('-','═')
f = f.replace('7','╗')
f = f.replace('|','║')
f = f.replace('J','╝')
f = f.replace('L','╚')
f = f.replace('F','╔')

# Has connection from
conn = {
    '═': [(-1, 0),(1, 0)],
    '╗': [(-1, 0),(0, 1)],
    '║': [( 0, 1),(0,-1)],
    '╝': [(-1, 0),(0,-1)],
    '╚': [( 0,-1),(1, 0)],
    '╔': [( 0, 1),(1, 0)]
}

maze = [[l for l in line] for line in f.split('\n')]
loop = {}

def get_S_pos(maze):
    for y,ln in enumerate(maze):
        for x,ch in enumerate(ln):
            if ch == 'S':
                return (x,y)
            
def change_S_to_pipe(maze, S_pos):
    x, y = S_pos[0], S_pos[1]
    
    for sym in conn:
        if all([bool((-dx, -dy) in conn[maze[y+dy][x+dx]]) for dx, dy in conn[sym]]):
            maze[y][x] = sym
            return sym

def visualize(maze):
    d = open("visualization.txt", "w", encoding="utf-8")
    for line in maze:
        for ch in line:
            d.write(ch[0])
        d.write('\n')


S_pos = get_S_pos(maze)


# Challenge 1
result = 0

change_S_to_pipe(maze, S_pos)
print("Starting: ",S_pos)
visualize(maze)

x, y = S_pos
while (x, y) not in loop:
    
    loop[(x, y)] = maze[y][x]
    result += 1
    
    for dx, dy in conn[maze[y][x]]:
        nx, ny = x+dx, y+dy
        if (nx, ny) not in loop:
            x, y = nx, ny
            break

#result = math.floor(get_loop_N(maze, S_pos, *get_S_dir(maze, S_pos))/2)
print("CH1: " + str(result // 2))
# 8

# Challenge 2
result = 0

# Change unused piped to '.'
for y, line in enumerate(maze):
    for x, ch in enumerate(line):
        if (x,y) not in loop:
            maze[y][x] = '.'
            
visualize(maze)

parity = 0

for y in range(0, len(maze)):
    for x in range(0, len(maze[0])):
        if maze[y][x] in ['║','╚','╝']:
            parity += 1
            
        if maze[y][x] == '.' and parity%2 == 0:
            maze[y][x] = 'O'
        elif maze[y][x] == '.': 
            result += 1
            maze[y][x] = 'I'
            
visualize(maze)

print("CH2: " + str(result))
#