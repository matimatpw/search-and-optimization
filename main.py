import numpy as np
from dataset import (
    FILLED_DATASET,
    MUST_ROTATE_DATASET,
    items_10_10_10_dataset,
    cube_dataset,
    Dataset,
    C_20_20_20__B_15_ALL_FITS,
    test_datasets,
    C_20_20_10__B_15_ALL_FITS,
    GIGA_DATASET,
)
from Parameters import Parameters
from Item import Item
from Visualizer import Visualizer
from Solver import Solver
from plots import Plotter, PlotType
import numpy as np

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

from dataset import input_dataset
dataset = input_dataset
# giga_dataset = GIGA_DATASET
params = Parameters()
solver = Solver(dataset=dataset, parameters=params)


visualizer = Visualizer(dataset.container, info=f"20x20x10_{dataset.len}Boxes")


def main():
    best_chromosome, best_fitness, generations = solver.run_algorithm()

    print("\nBest Packing Solution:")
    print(f"Best Fitness = {best_fitness}")
    print(f"Generations ran = {generations}")
    all_items = []

    for i, (x, y, z, rot) in enumerate(best_chromosome):
        new_item = Item(i + 1, (x, y, z), rot, dataset.items[i])
        all_items.append(new_item)
        print(new_item)

    filtered_items = Solver.filter_overlapping_items(all_items)
    not_packed_items = [item for item in all_items if item not in filtered_items]

    print("\nNot Packed items:\n")
    for item in not_packed_items:
        print("not packed: ", item)

    print("Items packed: " , len(filtered_items))

    visualizer.visualize_packing_3d(filtered_items)

main()

# def plots():
#     plotter = Plotter(dataset=C_20_20_10__B_15_ALL_FITS)

#     population_size_range = np.linspace(4, 100, 10, dtype=int)
#     generations_range = np.linspace(200, 2000, 200, dtype=int)
#     mutation_rate_range = np.linspace(0.01, 0.1, 10)
#     crossover_rate_range = np.linspace(0.1, 1.0, 10)
#     elite_selection_amount_range = np.linspace(1, 10, 10, dtype=int)
#     maximum_mutation_distance_range = np.linspace(1, 50, 10, dtype=int)

#     plotter.plot_parameter_vs_metric(
#         population_size_range,
#         param_name="population_size",
#         plot_type=PlotType.FIT_CONTAINERS,
#     )


# plots()
main()
