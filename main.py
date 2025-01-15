import random
from typing import List
import plotly.graph_objects as go
from dataset import items_10_10_10_dataset, medium_dataset, full_container_dataset, cube_dataset, Dataset
from Parameters import Parameters
from Item import Item
from Visualizer import Visualizer
from Solver import Solver

# Test examples

# items = [(3, 4, 2), (2, 2, 3), (2, 2, 2), (1, 2, 3), (3, 4, 2),
#          (3, 4, 3), (3, 4, 2), (3, 4, 3), (3, 4, 2), (3, 4, 3), (3, 4, 2),
#          (3, 4, 2), (2, 2, 3), (2, 2, 2), (1, 2, 3), (3, 4, 2),
#          (3, 4, 3), (3, 4, 2), (3, 4, 3), (3, 4, 2), (3, 4, 3), (3, 4, 2)
#          ]  # (width, height, depth)
# items = [
#     (10, 10, 10),
#     (10, 10, 5),
#     (10, 10, 5),
#     (10, 5, 5),
#     (10, 5, 5),
#     (10, 5, 5),
#     (10, 5, 5),
#     (5, 5, 5),
#     (5, 5, 5),
#     (5, 5, 5),
#     (5, 5, 5),
#     (5, 5, 5),
#     (5, 5, 5),
#     (5, 5, 5),
#     (5, 5, 5)
# ]

# items = [
#     (10, 10, 10),
#     (10, 10, 10),
#     (10, 10, 10),
#     (10, 10, 10),
#     (10, 10, 10),
#     (10, 10, 10),
#     (10, 10, 10),
#     (10, 10, 10),
# ]

# items = [
#     (12, 6, 4),
#     (10, 7, 5),
#     (8, 8, 4),
#     (10, 5, 3),
#     (6, 6, 6),
#     (6, 6, 6),
#     (8, 5, 4),
#     (8, 4, 5),
#     (5, 5, 5),
#     (7, 5, 3),
#     (6, 6, 3),
#     (7, 4, 3),
#     (5, 5, 5),
#     (5, 5, 5),
#     (6, 6, 4)
# ]


params = Parameters()
solver = Solver(dataset=items_10_10_10_dataset, parameters=params)



visualizer = Visualizer(items_10_10_10_dataset.container, info=f"10x10x10_{items_10_10_10_dataset.len}Boxes")


best_chromosome, best_fitness = solver.run_algorithm()

print("\nBest Packing Solution:")
print(f"Best Fitness = {best_fitness}")
all_items = []
for i, (x, y, z, rot) in enumerate(best_chromosome):
    new_item = Item(i+1, (x, y, z), rot, items_10_10_10_dataset.items[i])
    all_items.append(new_item)
    print(new_item)

# filtered_items = filter_overlapping_items(all_items)

# print("Items packed: " , len(filtered_items))

visualizer.visualize_packing_3d(all_items)



