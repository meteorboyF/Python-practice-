tree = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F', 'G'],
    'D': [5],
    'E': [6],
    'F': [3],
    'G': [9]
}
root = 'A'

pruned_nodes = []

def minimax_alpha_beta(node_name, depth, is_maximizing_player, alpha, beta):
    
    if isinstance(tree[node_name][0], int):
        return tree[node_name][0]

    children = tree[node_name]

    if is_maximizing_player:
        best_val = -float('inf')
        for i in range(len(children)):
            child_name = children[i]
            value = minimax_alpha_beta(child_name, depth + 1, False, alpha, beta)
            best_val = max(best_val, value)
            alpha = max(alpha, best_val)
            if beta <= alpha:
                pruned_nodes.extend(children[i+1:])
                break
        return best_val
    else:
        best_val = float('inf')
        for i in range(len(children)):
            child_name = children[i]
            value = minimax_alpha_beta(child_name, depth + 1, True, alpha, beta)
            best_val = min(best_val, value)
            beta = min(beta, best_val)
            if beta <= alpha:
                pruned_nodes.extend(children[i+1:])
                break
        return best_val

optimal_value = minimax_alpha_beta(root, 0, True, -float('inf'), float('inf'))

print(f"Optimal Value: {optimal_value}")
print(f"Pruned Nodes: {pruned_nodes}")