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



dataset = FILLED_DATASET
params = Parameters()
solver = Solver(dataset=dataset, parameters=params)


visualizer = Visualizer(dataset.container, info="solution")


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
