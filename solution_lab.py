from collections import deque
    

def determination(labyrinthe):
    lignes = len(labyrinthe)
    colonne = len(labyrinthe[0])
    for line in range (lignes):
        for col in range (colonne):
            if labyrinthe[line][col]=="S":
                depart=(line,col)
            if labyrinthe[line][col]=="D":  
                arrive=(line,col)
    return depart,arrive
            
               

def solution(labyrinthe):
    depart,arrive=determination(labyrinthe)
    file = deque([depart])
    visited = {depart}
    lignes = len(labyrinthe)
    colonne = len(labyrinthe[0])
    
    
    parents = {depart : None}
    
    while file :
        line , col = file.popleft()
        if (line,col)== arrive:
            chemin = []
            courant = arrive
            while courant is not None:
                
                chemin.append(courant)
                
                courant = parents[courant]
                
            chemin.reverse()
            return chemin 
            
        for dx , dy in [(0 , 1) , (0 , -1) , (1 , 0) , (-1 , 0)]:
            
            nline , ncol = line + dx , col + dy
            if 0 <= nline < lignes and 0 <= ncol < colonne and (nline , ncol) not in visited and labyrinthe[nline][ncol] != 1:
                visited.add((nline , ncol))
                parents[(nline , ncol)] = (line , col)
                file.append( (nline , ncol) )         
        
    return None


labyrinthe = [
['S', 0, 1, 0, 0],
[0, 0, 1, 0, 1],
[1, 0, 0, 0, 'D'],
]

print(solution(labyrinthe))