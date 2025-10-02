# The minimax function recursively explores the game tree to find the optimal move.
#
# Parameters:
# - position: The index in the `scores` array representing the current node.
# - depth: The remaining levels to search in the tree.
# - alpha: The best score (highest) the maximizing player can guarantee.
# - beta: The best score (lowest) the minimizing player can guarantee.
# - maximizingPlayer: A boolean, True for the maximizer's turn, False for the minimizer's.
# - scores: The list representing the tree, where leaf nodes have scores.

def minimax(position, depth, alpha, beta, maximizingPlayer, scores):

    # --- GENERALIZED BASE CASE ---
    # We need a condition to stop the recursion. This happens when:
    # 1. We have reached the maximum search depth (`depth == 0`).
    # 2. The current node is a leaf node (it has no children).
    #
    # How we check for a leaf node in an array-based tree:
    # For a node at index `position`, its left child is at `2 * position + 1`.
    # If this child's index is outside the array's bounds, the node has no children.
    
    left_child_index = 2 * position + 1
    if depth == 0 or left_child_index >= len(scores):
        # If either condition is true, we are at a base case.
        # We return the static evaluation score of the current node.
        return scores[position]

    # --- MAXIMIZING PLAYER'S TURN ---
    # The goal is to find the move that results in the highest score.
    if maximizingPlayer:
        maxEval = float('-inf')  # Start with the worst possible score for the maximizer.
        
        # We iterate through the potential children of the current node (left and right).
        for i in range(2):
            child_position = 2 * position + 1 + i

            # Safety Check: Ensure the child node is actually within the tree.
            if child_position < len(scores):
                # Recursive call for the child node.
                # - Depth is reduced by 1.
                # - The turn switches to the minimizing player (False).
                eval = minimax(child_position, depth - 1, alpha, beta, False, scores)
                
                # Update maxEval with the best (highest) score found so far.
                maxEval = max(maxEval, eval)
                
                # Update alpha, the maximizer's best guaranteed score.
                alpha = max(alpha, eval)
                
                # --- ALPHA-BETA PRUNING ---
                # If beta (minimizer's best) is less than or equal to alpha (maximizer's best),
                # it means the minimizer has already found a better path elsewhere in the tree.
                # The maximizer would never choose this path, so we can stop exploring it.
                if beta <= alpha:
                    break  # Prune this branch.
                    
        return maxEval

    # --- MINIMIZING PLAYER'S TURN ---
    # The goal is to find the move that results in the lowest score.
    else:
        minEval = float('inf')  # Start with the worst possible score for the minimizer.
        
        # Iterate through the potential children.
        for i in range(2):
            child_position = 2 * position + 1 + i

            # Safety Check: Ensure the child node exists.
            if child_position < len(scores):
                # Recursive call for the child node.
                # - Depth is reduced by 1.
                # - The turn switches back to the maximizing player (True).
                eval = minimax(child_position, depth - 1, alpha, beta, True, scores)
                
                # Update minEval with the best (lowest) score found so far.
                minEval = min(minEval, eval)
                
                # Update beta, the minimizer's best guaranteed score.
                beta = min(beta, eval)
                
                # --- ALPHA-BETA PRUNING ---
                # The condition remains the same. If the minimizer's guaranteed score (beta)
                # is worse for it than the maximizer's guaranteed score (alpha),
                # the maximizer will not let the game reach this state.
                if beta <= alpha:
                    break  # Prune this branch.
                    
        return minEval

# --- Example Usage ---

# The tree is represented as a list (or array). The structure is assumed to be a
# complete binary tree, where children of node `i` are at `2*i+1` and `2*i+2`.
# Internal nodes can have placeholder values (like 0) as they will be overwritten
# by the algorithm's calculations. The important values are the scores at the leaf nodes.

# Indices: 0  1  2  3   4   5  6   7  8  9  10  11  12
scores = [ 0, 0, 0, 0,  0,  0, 0, -1, 3, 5, 0, -6, -4] # Tree from the image
# Note: The original image's tree isn't perfectly complete, but this array representation
# is sufficient because our code checks if child indices are valid.

# Initial call to start the algorithm.
# - Start at the root (position 0).
# - Set a search depth of 3.
# - Initialize alpha to negative infinity and beta to positive infinity.
# - Start with the maximizing player (True).
optimal_value = minimax(0, 3, float('-inf'), float('inf'), True, scores)

print(f"The optimal value for the maximizing player is: {optimal_value}")