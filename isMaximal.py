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
    # generate test cases
    # 1. empty clique, empty graph
    G1 = []
    C1 = set()
    print("Test 1:", isMaximal(G1, C1))  # Expected: True

    # 2. empty clique, nonempty graph
    G2 = [{1}, {0}]
    C2 = set()
    print(G2)
    print("Test 2:", isMaximal(G2, C2))  # Expected: False

    # 3. single vertex clique, single vertex graph
    G3 = [set()]
    C3 = {0}
    print(G3)
    print("Test 3:", isMaximal(G3, C3))  # Expected: True

    # 4. single vertex clique, 2 vertex graph with connection
    G4 = [{1}, {0}]
    C4 = {0}
    print("Test 4:", isMaximal(G4, C4))  # Expected: False

    # 5. single vertex clique, 2 vertex graph with no connections
    G5 = [set(), set()]
    C5 = {0}
    print("Test 5:", isMaximal(G5, C5))  # Expected: True

    # 6. 2 vertex clique, 2 vertex graph with connections
    G6 = [{1}, {0}]
    C6 = {0, 1}
    print("Test 6:", isMaximal(G6, C6))  # Expected: True

    # 7. 2 vertex clique, 3 vertex graph with full connection
    G7 = [{1, 2}, {0, 2}, {0, 1}]
    C7 = {0, 1}
    print("Test 7:", isMaximal(G7, C7))  # Expected: False

    # 8. 4 vertex clique, graph has 7 vertices with the maximal clique being 5 vertices
    G8 = [
        {1,2,3,4,5},    # 0
        {0,2,3,4,5},    # 1
        {0,1,3,4,5},    # 2
        {0,1,2,4,5},    # 3
        {0,1,2,3,5},    # 4
        {0,1,2,3,4,6},  # 5
        {5},            # 6
    ]
    C8 = {6}
    print("Test 8:", isMaximal(G8, C8))  # Expected: False

    # 9. 3-vertex maximal clique (complete triangle)
    G9 = [{1, 2}, {0, 2}, {0, 1}]
    C9 = {0, 1, 2}
    print("Test 9:", isMaximal(G9, C9))  # Expected: True

    # 10. 3-vertex clique that can be extended to 4-vertex (complete K4)
    G10 = [{1, 2, 3}, {0, 2, 3}, {0, 1, 3}, {0, 1, 2}]
    C10 = {0, 1, 2}
    print("Test 10:", isMaximal(G10, C10))  # Expected: False

    # 11. 4-vertex maximal clique (complete K4)
    G11 = [{1, 2, 3}, {0, 2, 3}, {0, 1, 3}, {0, 1, 2}]
    C11 = {0, 1, 2, 3}
    print("Test 11:", isMaximal(G11, C11))  # Expected: True

    # 12. Star graph - center vertex alone (non-maximal)
    G12 = [{1, 2, 3}, {0}, {0}, {0}]
    C12 = {0}
    print("Test 12:", isMaximal(G12, C12))  # Expected: False

    # 13. Star graph - center + one leaf (maximal)
    G13 = [{1, 2, 3}, {0}, {0}, {0}]
    C13 = {0, 1}
    print("Test 13:", isMaximal(G13, C13))  # Expected: True

    # 14. Disconnected graph - clique in one component
    G14 = [{1}, {0}, {3}, {2}]  # Two disconnected edges: 0-1 and 2-3
    C14 = {0, 1}
    print("Test 14:", isMaximal(G14, C14))  # Expected: True

    # 15. Path graph - middle edge is maximal
    G15 = [{1}, {0, 2}, {1, 3}, {2}]  # Path: 0-1-2-3
    C15 = {1, 2}
    print("Test 15:", isMaximal(G15, C15))  # Expected: True

    # 16. Single isolated vertex in larger graph
    G16 = [set(), {2, 3}, {1, 3}, {1, 2}]  # Vertex 0 isolated, vertices 1,2,3 form triangle
    C16 = {0}
    print("Test 16:", isMaximal(G16, C16))  # Expected: True

    # 17. Multiple possible extensions
    G17 = [{1, 2, 3, 4}, {0}, {0}, {0}, {0}]  # Star with center 0
    C17 = {1}  # Just a leaf vertex
    print("Test 17:", isMaximal(G17, C17))  # Expected: False