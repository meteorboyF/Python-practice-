# --- ASSUMPTIONS FOR THIS CODE TO RUN ---
# 1. A dictionary named 'tree' must exist that defines the game tree's structure and leaf values.
#    Example: tree = {'A': ['B', 'C'], 'B': ['D', 'E'], 'C': ['F', 'G'],
#                     'D': [3], 'E': [5], 'F': [2], 'G': [9]}
#
# 2. A list named 'pruned_nodes' must be initialized to store the names of nodes that are pruned.
#    Example: pruned_nodes = []
#
# 3. A variable 'root' must be defined with the starting node's name.
#    Example: root = 'A'
# -----------------------------------------


def minimax_alpha_beta(node_name, depth, is_maximizing_player, alpha, beta):
    """
    Implements the Minimax algorithm with Alpha-Beta Pruning.

    Parameters:
    - node_name: The key (string) of the current node in the 'tree' dictionary.
    - depth: Tracks the current level in the tree (starts at 0 for the root).
    - is_maximizing_player: Boolean, True for Maximizer's turn, False for Minimizer's.
    - alpha: The best score the Maximizer can currently guarantee.
    - beta: The best score the Minimizer can currently guarantee.
    """
    
    # --- BASE CASE ---
    # The recursion stops when it reaches a terminal (leaf) node.
    # This implementation defines a leaf node as one whose value in the dictionary
    # is a list containing exactly one element (the score).
    if len(tree[node_name]) == 1:
        return tree[node_name][0]

    # Retrieve the list of children for the current internal node.
    children = tree[node_name]

    # --- MAXIMIZING PLAYER'S TURN ---
    if is_maximizing_player:
        # Initialize the best value for the maximizer to negative infinity.
        best_val = -float('inf')
        
        # We must loop with an index 'i' to know which children are skipped during a prune.
        for i in range(len(children)):
            child_name = children[i]
            
            # --- RECURSIVE CALL ---
            # Call the function for the child node.
            # - The depth is increased by 1 to indicate moving one level down.
            # - The player type is switched to Minimizer (False).
            value = minimax_alpha_beta(child_name, depth + 1, False, alpha, beta)
            
            # Update the best value found so far for the Maximizer.
            best_val = max(best_val, value)
            
            # Update alpha, which is the best value the Maximizer can guarantee on this path.
            alpha = max(alpha, best_val)
            
            # --- PRUNING CONDITION ---
            # If beta (Minimizer's best) is less than or equal to alpha (Maximizer's best),
            # the Minimizer would have already avoided this path. We can stop searching.
            if beta <= alpha:
                # Log the pruned nodes. 'children[i+1:]' gets all the remaining siblings
                # of the current child that will now be skipped.
                pruned_nodes.extend(children[i+1:])
                break # Exit the loop to prune the remaining branches.
                
        return best_val
        
    # --- MINIMIZING PLAYER'S TURN ---
    else: 
        # Initialize the best value for the minimizer to positive infinity.
        best_val = float('inf')
        
        # Loop through the children with an index.
        for i in range(len(children)):
            child_name = children[i]
            
            # --- RECURSIVE CALL ---
            # Call the function for the child node.
            # - Depth is increased by 1.
            # - Player type is switched back to Maximizer (True).
            value = minimax_alpha_beta(child_name, depth + 1, True, alpha, beta)

            # Update the best value found so far for the Minimizer.
            best_val = min(best_val, value)
            
            # Update beta, which is the best value the Minimizer can guarantee on this path.
            beta = min(beta, best_val)
            
            # --- PRUNING CONDITION ---
            # The condition remains the same. If the Maximizer already has a better option (alpha)
            # than what the Minimizer can achieve here (beta), we stop.
            if beta <= alpha:
                # Log the remaining sibling nodes that are now being pruned.
                pruned_nodes.extend(children[i+1:])
                break # Exit the loop.
                
        return best_val

# --- EXAMPLE OF HOW TO RUN THIS CODE ---
# (You would need to define these variables before calling the function)

# 1. Define the tree structure as a dictionary
tree = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F', 'G'],
    'D': [3, 1], # Let's make this one non-leaf to show it works
    'E': [5],
    'F': [1],
    'G': [0, -1],
    (3, 1): [10, 2], # Example showing deeper nodes
    (0, -1): [4, 2]
}

# 2. Define the root node and the list to store pruned nodes
root = 'A'
pruned_nodes = []

# 3. Initial call to the function
# - Start at the 'root' node.
# - Initial depth is 0.
# - Start as the Maximizing Player (True).
# - Initialize alpha to -infinity and beta to +infinity.
optimal_value = minimax_alpha_beta(root, 0, True, -float('inf'), float('inf'))

# 4. Print the final results
print(f"Optimal Value: {optimal_value}")
print(f"Pruned Nodes: {pruned_nodes}")