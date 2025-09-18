def isMaximal(G, C):
    # handle empty clique behavior
    if len(C) == 0:
        if len(G) == 0: # if a graph is empty then the empty clique is maximal
            return True
        else:
            return False
    return len(set.intersection(*[G[v] for v in C])) == 0 

print(isMaximal([{0,1}, {0,2}, {1,2}], {0,1,2}))