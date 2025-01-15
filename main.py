import random
from typing import List
import plotly.graph_objects as go
from dataset import items_10_10_10, medium_dataset, full_container_dataset, cube_dataset, Dataset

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
population_size = 100
generations = 1000
mutation_rate = 0.05
crossover_rate = 0.75
elite_selection_amount = 8
maximum_mutation_distance = 20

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


class Item:
    def __init__(self, id, position, rotation, size):
        self.id = id
        self.position = position
        self.rotation = rotation
        self.size = size

    def overlaps_with(self, other):
        for i in range(3):
            if not (self.position[i] + self.size[i] > other.position[i] and \
                    other.position[i] + other.size[i] > self.position[i]):
                return False
        return True

    def __repr__(self):
        return f"Item {self.id} - Position: {self.position}, Size: {self.size}"

def filter_overlapping_items(items: List[Item]):
    filtered_list = []
    for item in items:
        if all(not item.overlaps_with(filtered_item) for filtered_item in filtered_list):
            filtered_list.append(item)
    return filtered_list



def visualize_packing_3d(items: List[Item], filename="packing_solution.html"):
    fig = go.Figure()

    fig.add_trace(go.Mesh3d(
        x=[0, container_width, container_width, 0, 0, 0, container_width, container_width],
        y=[0, 0, container_height, container_height, 0, container_height, container_height, 0],
        z=[0, 0, 0, 0, container_depth, container_depth, container_depth, container_depth],
        opacity=0.1,
        color="gray"
    ))

    for item in items:
        x, y, z = item.position
        item_width, item_height, item_depth = item.size
        rot = item.rotation

        if rot == 90:
            item_width, item_height = item_height, item_width

        vertices_x = [
            x, x + item_width, x + item_width, x, x, x + item_width, x + item_width, x
        ]
        vertices_y = [
            y, y, y + item_height, y + item_height, y, y, y + item_height, y + item_height
        ]
        vertices_z = [
            z, z, z, z, z + item_depth, z + item_depth, z + item_depth, z + item_depth
        ]

        triangles = [
            (0, 1, 2), (0, 2, 3),
            (4, 5, 6), (4, 6, 7),
            (0, 1, 5), (0, 5, 4),
            (2, 3, 7), (2, 7, 6),
            (0, 3, 7), (0, 7, 4),
            (1, 2, 6), (1, 6, 5)
        ]

        random_color = "rgb({},{},{})".format(
            random.randint(0, 255), random.randint(0, 255), random.randint(0, 255)
        )

        fig.add_trace(go.Mesh3d(
            x=vertices_x,
            y=vertices_y,
            z=vertices_z,
            i=[t[0] for t in triangles],
            j=[t[1] for t in triangles],
            k=[t[2] for t in triangles],
            opacity=1,
            color=random_color,
            flatshading=True
        ))

        edges = [
            (0, 1), (1, 2), (2, 3), (3, 0),
            (4, 5), (5, 6), (6, 7), (7, 4),
            (0, 4), (1, 5), (2, 6), (3, 7)
        ]

        for edge in edges:
            fig.add_trace(go.Scatter3d(
                x=[vertices_x[edge[0]], vertices_x[edge[1]]],
                y=[vertices_y[edge[0]], vertices_y[edge[1]]],
                z=[vertices_z[edge[0]], vertices_z[edge[1]]],
                mode='lines',
                line=dict(color='black', width=2),
                showlegend=False
            ))

        fig.add_trace(go.Scatter3d(
            x=[x + item_width / 2],
            y=[y + item_height / 2],
            z=[z + item_depth / 2],
            text=[f'Item {item.id}'],
            mode="text",
            showlegend=False
        ))

    fig.update_layout(
        title="3D Bin Packing Visualization",
        scene=dict(
            xaxis=dict(range=[0, container_width]),
            yaxis=dict(range=[0, container_height]),
            zaxis=dict(range=[0, container_depth]),
            aspectmode='auto'
        ),
        margin=dict(l=0, r=0, b=0, t=40),
        scene_camera=dict(
            eye=dict(x=1.5, y=1.5, z=1.5)
        )
    )

    fig.write_html(filename)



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

visualize_packing_3d(all_items)



