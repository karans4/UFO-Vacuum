import math
from itertools import permutations

def euclidean_distance(p1, p2):
    """Calculates the straight-line distance between two points."""
    return math.sqrt((p1[0] - p2[0])**2 + (p1[1] - p2[1])**2)

def solve_tsp(origin, points):
    nodes = [origin] + points
    num_nodes = len(nodes)
    
    # We want to visit all points in 'points' and return to nodes[0] (origin)
    # Generate all possible orders of the middle points
    point_indices = list(range(1, num_nodes))
    
    min_distance = float('inf')
    best_path = []

    for proto_path in permutations(point_indices):
        # Build path: Origin -> Points in permutation -> Origin
        current_path = [0] + list(proto_path) + [0]
        current_distance = 0
        
        for i in range(len(current_path) - 1):
            start_node = nodes[current_path[i]]
            end_node = nodes[current_path[i+1]]
            current_distance += euclidean_distance(start_node, end_node)
        
        if current_distance < min_distance:
            min_distance = current_distance
            best_path = [nodes[i] for i in current_path]

    return best_path, min_distance

# Input Data
origin_point = (0, 0)
target_coords = [(1, 2), (3, 2), (2.5, 3.5)]

# Execution
path, total_dist = solve_tsp(origin_point, target_coords)

print(f"Optimal Path: {path}")
print(f"Total Distance: {total_dist:.2f}")
