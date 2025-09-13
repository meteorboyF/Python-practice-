# The minimax function is the core of the algorithm. It recursively explores the game tree
# to find the optimal move.
#
# Parameters:
# - position: The current node or state of the game we are evaluating. In this example, it's an index into the `scores` list.
# - depth: How many levels deeper we want to search in the tree. The search stops when depth is 0.
# - alpha: The best value (highest score) that the maximizing player can currently guarantee. Initialized to negative infinity.
# - beta: The best value (lowest score) that the minimizing player can currently guarantee. Initialized to positive infinity.
# - maximizingPlayer: A boolean that is True if it's the maximizer's turn, and False if it's the minimizer's turn.

def minimax(position, depth, alpha, beta, maximizingPlayer):

    # Base case for the recursion.
    # The recursion stops if we've reached the maximum search depth or if the current node is a terminal node (a leaf).
    # A terminal node has no children to explore. In this example, leaf nodes are the values greater than the initial depth.
    if depth == 0 or position >= len(scores) - 4: # Simple check for leaf nodes in this specific tree structure
        return scores[position]

    # If it is the Maximizer's turn.
    # The goal is to find the move that leads to the highest possible score.
    if maximizingPlayer:
        maxEval = float('-inf') # Initialize the best score for the maximizer to negative infinity.
        
        # We look at the possible next moves from the current position.
        # In this simple tree, the children of a node at index 'i' are at '2*i + 1' and '2*i + 2'.
        # This loop iterates through the children of the current node.
        for i in range(2): # Assuming a binary tree structure
            child_position = 2 * position + 1 + i
            
            # Make a recursive call for each child.
            # The depth is decreased by 1, and we switch to the minimizing player's turn (maximizingPlayer = False).
            eval = minimax(child_position, depth - 1, alpha, beta, False)
            
            # Update maxEval with the highest score found so far.
            maxEval = max(maxEval, eval)
            
            # Update alpha. Alpha is the best score the maximizer can guarantee.
            alpha = max(alpha, eval)
            
            # This is the Alpha-Beta Pruning step.
            # If beta is less than or equal to alpha, it means the minimizing player has already found a better option
            # in another branch. Therefore, we don't need to explore this branch any further.
            if beta <= alpha:
                break # Prune the remaining children of this node.
                
        return maxEval # Return the best score found for the maximizer.

    # If it is the Minimizer's turn.
    # The goal is to find the move that leads to the lowest possible score.
    else:
        minEval = float('inf') # Initialize the best score for the minimizer to positive infinity.

        # Iterate through the children of the current node.
        for i in range(2): # Assuming a binary tree structure
            child_position = 2 * position + 1 + i

            # Make a recursive call for each child.
            # The depth is decreased by 1, and we switch to the maximizing player's turn (maximizingPlayer = True).
            eval = minimax(child_position, depth - 1, alpha, beta, True)
            
            # Update minEval with the lowest score found so far.
            minEval = min(minEval, eval)
            
            # Update beta. Beta is the best score the minimizer can guarantee.
            beta = min(beta, eval)
            
            # The Alpha-Beta Pruning step.
            # If beta is less than or equal to alpha, it means the maximizing player has already found a better option
            # in another branch. There is no need to explore this branch further.
            if beta <= alpha:
                break # Prune the remaining children of this node.
                
        return minEval # Return the best score found for the minimizer.

# --- Example Usage ---

# The leaf node values from the example tree, read from left to right.
# We are representing the tree as a list to simplify the logic for finding children nodes.
# The structure is:
# Level 0: Node 0
# Level 1: Nodes 1, 2
# Level 2: Nodes 3, 4, 5, 6
# Level 3 (Leaves): Nodes 7, 8, 9, 10, 11, 12, 13, 14 (we only need the first 4 for this example)
# The values for non-leaf nodes (like 3, 3, <=-4) are not stored here as they are calculated by the algorithm.
# We'll put placeholders (0) for the internal nodes.
scores = [0, 0, 0, 0, 0, 0, 0, -1, 3, 5, 0, -6, -4, 0, 0] # Extended to fit the tree structure

# This is the initial call to the minimax function.
# - We start at the root of the tree (position 0).
# - We want to search to a depth of 3.
# - alpha is initialized to negative infinity.
# - beta is initialized to positive infinity.
# - We start with the maximizing player's turn (True).
optimal_value = minimax(0, 3, float('-inf'), float('inf'), True)

print(f"The optimal value for the maximizing player is: {optimal_value}")