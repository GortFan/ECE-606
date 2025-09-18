"""
You are not allowed to import anything.
But you may introduce any subroutines you like.
"""
def get_left_subtree_size(size):
    if size <= 1:
        return 0
    # main logic
    # determine height of tree
    h = 0
    while complete_nodes < size:
        complete_nodes += 2**h
        h += 1
    if complete_nodes > size:
        rem = size - complete_nodes + 2**h
        h -= 1
    else:
        rem = 0
    
    while size > 0:
        size -= 2**h
        h += 1
    # remainder nodes not a part of a complete tree layer
    rem = size + 2**h

    if rem == 0: # tree is filled to the last layer fully
        return (size-1)/2
    else: # there is a layer which is not fully filled
        Lparents = (2**(h-1)) / 2
        if rem <= Lparents: # the remainding nodes exactly fill or partially fill the left subtree
            c = 0
            for i in range(h):
                c += 2**i
            return c + rem
        else: # left side is totally filled
            return (size-1)/2

def build_tree(nodes, tree_list, idx):
    if not nodes:
        return
    
    root = get_left_subtree_size(len(nodes))
    left = nodes[:root]
    right = nodes[root+1:]
    root = nodes[root]
    tree_list[idx] = root
    
    # recurse on each sub tree just created
    build_tree(left, tree_list, 2*idx + 1) 
    build_tree(right, tree_list, 2*idx + 2)
    
def noNoneBST(T):
    """
    T is a list that encodes a binary search tree as discussed
    in the assignment handout.

    Your code here
    """
    # Remove Nones
    T_values = [x for x in T if x is not None]
    
    if len(T_values) <= 1:
        return T_values
    
    # Sort 
    T_values = sorted(T_values)
    
    
    # make an empty array of same size as T_values
    tree_list = [None]*len(T)
    
    build_tree(T_values, tree_list, 0) # start at 0 since we always slice at the top root first
    
    return tree_list