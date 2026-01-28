from collections import deque

import copy

n = 3   # 8 puzzle

row = [ 1, 0, -1, 0 ]
col = [ 0, -1, 0, 1 ]

class node:

    def __init__(self, parent, mat, empty_tile_pos, level):
    
        self.parent = parent

        self.mat = mat

        self.empty_tile_pos = empty_tile_pos

        self.level = level
    
def printMatrix(mat):

    for i in range(n):
        for j in range(n):
            print("%d " % (mat[i][j]), end = " ")
        
        print()
        
def isSafe(x, y):

    return x >= 0 and x < n and y >= 0 and y < n

def newNode(mat, empty_tile_pos, new_empty_tile_pos, level, parent) -> node:

    new_mat = copy.deepcopy(mat)

    x1 = empty_tile_pos[0]
    y1 = empty_tile_pos[1]
    x2 = new_empty_tile_pos[0]
    y2 = new_empty_tile_pos[1]
    new_mat[x1][y1], new_mat[x2][y2] = new_mat[x2][y2], new_mat[x1][y1]

    new_node = node(parent, new_mat, new_empty_tile_pos, level)
    return new_node   
 
def solve(initial, empty_tile_pos, final):

    visited = set()

    q = deque()

    root = node(None, initial, empty_tile_pos, 0)

    q.append(root)
    visited.add(str(root.mat))

    while q:
        curr = q.popleft()

        if curr.mat == final:
            path = []
            while curr:
                path.append(curr.mat)
                curr = curr.parent
            path.reverse()
            for p in path:
                printMatrix(p)
                print()
            return
    
        empty_tile_pos = curr.empty_tile_pos

        for i in range(4):
            new_empty_tile_pos = [empty_tile_pos[0] + row[i], empty_tile_pos[1] + col[i]]

            if isSafe(new_empty_tile_pos[0], new_empty_tile_pos[1]):

                child = newNode(curr.mat, empty_tile_pos, new_empty_tile_pos, curr.level+1, curr)

                if str(child.mat) not in visited:
                    q.append(child)
                    visited.add(str(child.mat))
#Initial configuration
initial = [[ 1, 2, 3 ],
           [ 5, 6, 0 ],
           [ 7, 8, 4 ]]

#Final configuration
final = [[ 1, 2, 3 ],
         [ 5, 8, 6 ],
         [ 0, 7, 4 ]]

#Blank tile coordinates in initial configuration
empty_tile_pos = [ 1, 2 ]

#Function call to solve the puzzle
solve(initial, empty_tile_pos, final)
