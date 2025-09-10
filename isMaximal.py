"""
You are not allowed to import anything.
But you may introduce any subroutines you like.
"""

def isMaximal(G, C):
    """
    Your code here
    """
    # handle empty clique behavior
    if len(C) == 0:
        if len(G) == 0: # if a graph is empty then the empty clique is maximal
            return True
        else:
            return False

    return len(set.intersection(*[G[v] for v in C])) == 0 # your return value needs to be True/False