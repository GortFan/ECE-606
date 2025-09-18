"""
You are not allowed to import anything.
But you may introduce any subroutines you like.
"""
def get_LR_subtree_sizes(node_list):
    if len(node_list) <= 1:
        return 0
    # main logic
    # 1. determine height of tree
    n = len(node_list)
    h = 0
    while n > 0:
        n -= 2**h
        h += 1
    # remainder
    rem = n + 2**h
    # if remainder == 0, then the tree is balanced and the number of left is equal to half of the total - 1
    # else, the remainder is distributed to the parents in a predictable fashion
    # parents = 2**(h-1). and parents / 2 is the number of left parents
    # follow this procedure to determine Left (and by proxy Right) count with rem
    # Lparents = 2**(h-1) / 2
    # rem =- Lparents 
    # if rem <= 0 there are no Rparents and left = totalfilledlayernodes/2 + rem
    # else, left = totalfilledlayernodes/2 + lparents*2 and right = rem
    if rem == 0: # tree is filled to the last layer fully
        return (node_list-1)/2, (node_list-1)/2
    else: # there is a layer which is not fully filled
        Lparents = (2**(h-1)) / 2
        rem -= Lparents*2
        if rem <= 0: # the remainding nodes exactly fill or partially fill the left subtree
            pass # return the left and right
        else: # there is some overflow to move to the right subtree (overflow = rem)
            pass # return left and right again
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
    
    # TODO: Now you need to figure out how to arrange these sorted values
    # into a complete binary tree that is "full from the left"
    
    # make an empty array of same size as T_values
    # begin iteration, and track the iterator
    # check LR split from a mutated T_values to determine the root for that subset
    # PLACE: place the root for the subset at sigma(2*(iter) + sub_loop) <-
    # overview: split, then add the two splices to a matrix
    # iterate through the matrix and do the LR function on each inner list
    # once done take each inner list and make into a matrix
    return T_values  # This is just returning the sorted list - you need to fix this