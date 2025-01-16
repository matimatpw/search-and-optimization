from itertools import product
import random
from typing import List

from Item import Item
from Parameters import Parameters
from dataset import Dataset


class Solver:
    def __init__(self, dataset: Dataset, parameters: Parameters):
        self.items = dataset.items
        self.container_width = dataset.container.width
        self.container_height = dataset.container.height
        self.container_depth = dataset.container.depth
        self.population_size = parameters.population_size
        self.generations = parameters.generations
        self.mutation_rate = parameters.mutation_rate
        self.crossover_rate = parameters.crossover_rate
        self.elite_selection_amount = parameters.elite_selection_amount
        self.maximum_mutation_distance = self._calculate_maximum_mutation_distance(
            dataset
        )

    def _calculate_maximum_mutation_distance(self, dataset: Dataset):
        return round(
            (
                dataset.container.width
                + dataset.container.height
                + dataset.container.depth
            )
            / 3,
            0,
        )

    # Chromosome Representation: List of (x, y, z, rotation) for each item
    def generate_random_chromosome(self):
        chromosome = []
        for item in self.items:
            x = random.randint(0, self.container_width - item[0])
            y = random.randint(0, self.container_height - item[1])
            z = random.randint(0, self.container_depth - item[2])

            # Randomly select one of the six possible rotations
            rotation = random.choice([
                (item[0], item[1], item[2]),
                (item[1], item[0], item[2]),
                (item[0], item[2], item[1]),
                (item[2], item[0], item[1]),
                (item[1], item[2], item[0]),
                (item[2], item[1], item[0]),
            ])

            chromosome.append((x, y, z, rotation))
        return chromosome

    def fitness(self, chromosome):
        overlap_penalty = 0
        boundary_penalty = 0
        packed_items = 0

        for i, (x, y, z, rotation) in enumerate(chromosome):
            width, height, depth = rotation

            # Check boundary violation
            if (
                x + width > self.container_width
                or y + height > self.container_height
                or z + depth > self.container_depth
            ):
                boundary_penalty += 1
                continue

            # Check overlap with other items
            for j in range(i):
                x2, y2, z2, rotation2 = chromosome[j]
                width2, height2, depth2 = rotation2

                if not (
                    x + width <= x2
                    or x >= x2 + width2
                    or y + height <= y2
                    or y >= y2 + height2
                    or z + depth <= z2
                    or z >= z2 + depth2
                ):
                    overlap_penalty += 1
                    break

            if overlap_penalty == 0 and boundary_penalty == 0:
                packed_items += 1

        return packed_items - (boundary_penalty + overlap_penalty)

    # Selection: Tournament Selection
    def tournament_selection(self, population):
        tournament_size = 3  # TODO param?
        selected = random.sample(population, tournament_size)
        # print("selected ", selected)
        selected.sort(key=lambda x: self.fitness(x), reverse=True)
        return selected[0], selected[1]

    # Crossover: 1-Point Crossover
    def crossover(self, parent1, parent2):
        crossover_point = random.randint(0, len(self.items) - 1)
        child1 = parent1[:crossover_point] + parent2[crossover_point:]
        child2 = parent2[:crossover_point] + parent1[crossover_point:]
        return child1, child2

    # Mutation: Randomly change position or rotate in 3D space
    def mutate(self, chromosome):
        if random.random() < self.mutation_rate:
            index = random.randint(0, len(chromosome) - 1)
            x, y, z, rotation = chromosome[index]
            item_width, item_height, item_depth = rotation

            new_x = x + random.randint(
                -self.maximum_mutation_distance, self.maximum_mutation_distance
            )
            new_y = y + random.randint(
                -self.maximum_mutation_distance, self.maximum_mutation_distance
            )
            new_z = z + random.randint(
                -self.maximum_mutation_distance, self.maximum_mutation_distance
            )

            new_x = max(0, min(new_x, self.container_width - item_width))
            new_y = max(0, min(new_y, self.container_height - item_height))
            new_z = max(0, min(new_z, self.container_depth - item_depth))

            new_rotation = random.choice([
                (item_width, item_height, item_depth),
                (item_height, item_width, item_depth),
                (item_width, item_depth, item_height),
                (item_depth, item_width, item_height),
                (item_height, item_depth, item_width),
                (item_depth, item_height, item_width),
            ])

            chromosome[index] = (new_x, new_y, new_z, new_rotation)

        return chromosome

    def run_algorithm(self):
        population = [
            self.generate_random_chromosome() for _ in range(self.population_size)
        ]
        best_chromosome = None
        best_fitness = -float("inf")
        print(f"Running algorithm for population size: {self.population_size}")

        for generation in range(self.generations):
            new_population = []

            population.sort(key=lambda x: self.fitness(x), reverse=True)
            current_best_fitness = self.fitness(population[0])
            print(f"Generation {generation}: Best Fitness = {current_best_fitness}")

            if current_best_fitness >= best_fitness:
                best_fitness = current_best_fitness
                best_chromosome = population[0]

            # Stop condition: if all items fit inside already, stop algorithm
            if best_fitness == len(self.items):
                break

            # Elite chromosomes goes to next population always
            for index in range(self.elite_selection_amount):
                elite_chromosome = population[index]
                new_population.append(elite_chromosome)

            while len(new_population) < self.population_size:
                parent1, parent2 = self.tournament_selection(population)

                if random.random() < self.crossover_rate:
                    child1, child2 = self.crossover(parent1, parent2)
                    new_population.append(child1)
                    if len(new_population) < self.population_size:
                        new_population.append(child2)
                else:
                    new_population.append(parent1)
                    if len(new_population) < self.population_size:
                        new_population.append(parent2)

            new_population = [self.mutate(child) for child in new_population]

            population = new_population

        return best_chromosome, best_fitness, generation

    @staticmethod
    def filter_overlapping_items(items: List[Item]):
        overlap_dict = {item.id: [] for item in items}
        for item1, item2 in product(items, repeat=2):
            if item1.id != item2.id and are_items_overlapping(item1, item2):
                overlap_dict[item1.id].append(item2.id)

        while True:
            item_to_remove = max(
                overlap_dict, key=lambda id_: len(overlap_dict[id_]), default=None
            )
            if item_to_remove is None or len(overlap_dict[item_to_remove]) == 0:
                break

            del overlap_dict[item_to_remove]

            for key in overlap_dict.keys():
                if item_to_remove in overlap_dict[key]:
                    overlap_dict[key].remove(item_to_remove)

            items = [item for item in items if item.id != item_to_remove]

        return items


def are_items_overlapping(item1, item2):
    x1, y1, z1 = item1.position
    width1, height1, depth1 = item1.rotation

    x2, y2, z2 = item2.position
    width2, height2, depth2 = item2.rotation

    return not (
        x1 + width1 <= x2
        or x1 >= x2 + width2
        or y1 + height1 <= y2
        or y1 >= y2 + height2
        or z1 + depth1 <= z2
        or z1 >= z2 + depth2
    )
