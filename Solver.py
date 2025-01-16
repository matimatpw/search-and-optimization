import random
from typing import List
from dataset import Dataset
from Parameters import Parameters
from Item import Item


class Solver:
    def __init__(self, dataset: Dataset,
                 parameters: Parameters):
        self.items = dataset.items
        self.container_width = dataset.container.width
        self.container_height = dataset.container.height
        self.container_depth = dataset.container.depth
        self.population_size = parameters.population_size
        self.generations = parameters.generations
        self.mutation_rate = parameters.mutation_rate
        self.crossover_rate = parameters.crossover_rate
        self.elite_selection_amount = parameters.elite_selection_amount
        self.maximum_mutation_distance = self._calculate_maximum_mutation_distance(dataset)

    def _calculate_maximum_mutation_distance(self, dataset: Dataset):
        return round((dataset.container.width + dataset.container.height + dataset.container.depth) / 3, 0)

    # Chromosome Representation: List of (x, y, z, rotation) for each item
    def generate_random_chromosome(self):
        chromosome = []
        for item in self.items:
            x = random.randint(0, self.container_width - item[0])
            y = random.randint(0, self.container_height - item[1])
            z = random.randint(0, self.container_depth - item[2])
            rotation = random.choice([0, 90])
            chromosome.append((x, y, z, rotation))
        return chromosome

    def fitness(self, chromosome):
        overlap_penalty = 0
        boundary_penalty = 0
        packed_items = 0

        for i, (x, y, z, rot) in enumerate(chromosome):
            width, height, depth = self.items[i]

            if rot == 90:
                width, height = height, width

            # Check boundary violation
            if x + width > self.container_width or y + height > self.container_height or z + depth > self.container_depth:
                boundary_penalty += 1
                continue

            # Check overlap with other items
            for j in range(i):
                x2, y2, z2, rot2 = chromosome[j]
                width2, height2, depth2 = self.items[j]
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
    def tournament_selection(self, population):
        tournament_size = 3
        selected = random.sample(population, tournament_size)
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
            x, y, z, rot = chromosome[index]
            item_width, item_height, item_depth = self.items[index]

            new_x = x + random.randint(-self.maximum_mutation_distance, self.maximum_mutation_distance)
            new_y = y + random.randint(-self.maximum_mutation_distance, self.maximum_mutation_distance)
            new_z = z + random.randint(-self.maximum_mutation_distance, self.maximum_mutation_distance)

            new_x = max(0, min(new_x, self.container_width - item_width))
            new_y = max(0, min(new_y, self.container_height - item_height))
            new_z = max(0, min(new_z, self.container_depth - item_depth))

            new_rot = 90 if rot == 0 else 0

            chromosome[index] = (new_x, new_y, new_z, new_rot)

        return chromosome

    def run_algorithm(self):
        population = [self.generate_random_chromosome() for _ in range(self.population_size)]
        best_chromosome = None
        best_fitness = -float('inf')

        for generation in range(self.generations):
            new_population = []

            population.sort(key=lambda x: self.fitness(x), reverse=True)
            current_best_fitness = self.fitness(population[0])
            print(f"Generation {generation}: Best Fitness = {current_best_fitness}")

            if current_best_fitness > best_fitness:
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

        return best_chromosome, best_fitness

    @staticmethod
    def filter_overlapping_items(items: List[Item]):
        filtered_list = []
        for item in reversed(items):
            x, y, z = item.position
            width, height, depth = item.size
            should_add = True
            for item2 in items:
                if item.id == item2.id:
                    continue
                x2, y2, z2 = item2.position
                rot2 = item2.rotation
                width2, height2, depth2 = item2.size
                if rot2 == 90:
                    width2, height2 = height2, width2

                if not (x + width <= x2 or x >= x2 + width2 or
                        y + height <= y2 or y >= y2 + height2 or
                        z + depth <= z2 or z >= z2 + depth2):
                    del items[item.id - 1]
                    should_add = False
                    break

            if should_add:
                filtered_list.append(item)

        return filtered_list
