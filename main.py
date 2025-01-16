import random
from typing import List
import plotly.graph_objects as go
from dataset import GIGA_DATASET, MUST_ROTATE_DATASET, items_10_10_10_dataset, cube_dataset, Dataset, C_20_20_20__B_15_ALL_FITS, test_datasets, test_dataset2
from Parameters import Parameters
from Item import Item
from Visualizer import Visualizer
from Solver import Solver



dataset = GIGA_DATASET
params = Parameters()
solver = Solver(dataset=dataset, parameters=params)


visualizer = Visualizer(dataset.container, info=f"20x20x20_{dataset.len}Boxes")


best_chromosome, best_fitness = solver.run_algorithm()

print("\nBest Packing Solution:")
print(f"Best Fitness = {best_fitness}")
solver.fitness(best_chromosome)
all_items = []
for i, (x, y, z, rot) in enumerate(best_chromosome):
    new_item = Item(i+1, (x, y, z), rot, dataset.items[i])
    all_items.append(new_item)
    print(new_item)


filtered_items = Solver.filter_overlapping_items(all_items)
print("Items packed: " , len(filtered_items))

visualizer.visualize_packing_3d(all_items)


