import random
from typing import List
import plotly.graph_objects as go
from dataset import items_10_10_10, medium_dataset, full_container_dataset, cube_dataset, Dataset
from Parameters import Parameters
from Item import Item
from Visualizer import Visualizer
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

# Parameters
params = Parameters()

population_size = params.population_size
generations = params.generations
mutation_rate = params.mutation_rate
crossover_rate =params.crossover_rate
elite_selection_amount = params.elite_selection_amount
maximum_mutation_distance = params.maximum_mutation_distance

dataset = items_10_10_10
items = dataset.items
container = dataset.container
container_width = container.width
container_height = container.height
container_depth = container.depth


# Chromosome Representation: List of (x, y, z, rotation) for each item
def generate_random_chromosome():
    chromosome = []
    for item in items:
        x = random.randint(0, container_width - item[0])
        y = random.randint(0, container_height - item[1])
        z = random.randint(0, container_depth - item[2])
        rotation = random.choice([0, 90])
        chromosome.append((x, y, z, rotation))
    return chromosome


def fitness(chromosome):
    overlap_penalty = 0
    boundary_penalty = 0
    packed_items = 0

    for i, (x, y, z, rot) in enumerate(chromosome):
        width, height, depth = items[i]

        if rot == 90:
            width, height = height, width

        # Check boundary violation
        if x + width > container_width or y + height > container_height or z + depth > container_depth:
            boundary_penalty += 1
            continue

        # Check overlap with other items
        for j in range(i):
            x2, y2, z2, rot2 = chromosome[j]
            width2, height2, depth2 = items[j]
            if rot2 == 90:
                width2, height2 = height2, width2

            if not (x + width <= x2 or x >= x2 + width2 or
                    y + height <= y2 or y >= y2 + height2 or
                    z + depth <= z2 or z >= z2 + depth2):
                overlap_penalty += 1
                break

        if overlap_penalty == 0 and boundary_penalty == 0:
            packed_items += 1

    return packed_items - (boundary_penalty)

# Selection: Tournament Selection
def tournament_selection(population):
    tournament_size = 3
    selected = random.sample(population, tournament_size)
    selected.sort(key=lambda x: fitness(x), reverse=True)
    return selected[0], selected[1]

# Crossover: 1-Point Crossover
def crossover(parent1, parent2):
    crossover_point = random.randint(0, len(items) - 1)
    child1 = parent1[:crossover_point] + parent2[crossover_point:]
    child2 = parent2[:crossover_point] + parent1[crossover_point:]
    return child1, child2

# Mutation: Randomly change position or rotate in 3D space
def mutate(chromosome):
    if random.random() < mutation_rate:
        index = random.randint(0, len(chromosome) - 1)
        x, y, z, rot = chromosome[index]
        item_width, item_height, item_depth = items[index]

        new_x = x + random.randint(-maximum_mutation_distance, maximum_mutation_distance)
        new_y = y + random.randint(-maximum_mutation_distance, maximum_mutation_distance)
        new_z = z + random.randint(-maximum_mutation_distance, maximum_mutation_distance)

        new_x = max(0, min(new_x, container_width - item_width))
        new_y = max(0, min(new_y, container_height - item_height))
        new_z = max(0, min(new_z, container_depth - item_depth))

        new_rot = 90 if rot == 0 else 0

        chromosome[index] = (new_x, new_y, new_z, new_rot)

    return chromosome

def run_algorithm():
    population = [generate_random_chromosome() for _ in range(population_size)]
    best_chromosome = None
    best_fitness = -float('inf')

    for generation in range(generations):
        new_population = []

        population.sort(key=lambda x: fitness(x), reverse=True)
        current_best_fitness = fitness(population[0])
        print(f"Generation {generation}: Best Fitness = {current_best_fitness}")

        if current_best_fitness > best_fitness:
            best_fitness = current_best_fitness
            best_chromosome = population[0]

        # Stop condition: if all items fit inside already, stop algorithm
        if best_fitness == len(items):
            break

        # Elite chromosome goes to next population always
        for index in range(elite_selection_amount):
            elite_chromosome = population[index]
            new_population.append(elite_chromosome)


        while len(new_population) < population_size:
            parent1, parent2 = tournament_selection(population)

            if random.random() < crossover_rate:
                child1, child2 = crossover(parent1, parent2)
                new_population.append(child1)
                if len(new_population) < population_size:
                    new_population.append(child2)
            else:
                new_population.append(parent1)
                if len(new_population) < population_size:
                    new_population.append(parent2)

            new_population = [mutate(child) for child in new_population]

        population = new_population

    return best_chromosome, best_fitness




def filter_overlapping_items(items: List[Item]):
    filtered_list = []
    for item in items:
        if all(not item.overlaps_with(filtered_item) for filtered_item in filtered_list):
            filtered_list.append(item)
    return filtered_list

visualizer = Visualizer(container)






best_chromosome, best_fitness = run_algorithm()

print("\nBest Packing Solution:")
print(f"Best Fitness = {best_fitness}")
all_items = []
for i, (x, y, z, rot) in enumerate(best_chromosome):
    new_item = Item(i+1, (x, y, z), rot, items[i])
    all_items.append(new_item)
    print(new_item)

# filtered_items = filter_overlapping_items(all_items)

# print("Items packed: " , len(filtered_items))

visualizer.visualize_packing_3d(all_items)



