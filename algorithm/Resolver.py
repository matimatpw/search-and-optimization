import math
import random
import numpy as np

MAXIMUM_HANDLED_VOLUME_DIMENSION = 10000000
BOXES_OUT_OF_CONTAINER_PENALTY_MULTIPLIER = 5

def generate_random_boxes(num_boxes=20, container_dimensions=(100, 100, 100), seed=None):
    container_length, container_width, container_height = container_dimensions
    box_lengths = []
    box_widths = []
    box_heights = []

    if seed is not None:
        random.seed(seed)

    for _ in range(num_boxes):
        box_lengths.append(int(random.uniform(1/6 * container_length, 1/4 * container_length)))
        box_widths.append(int(random.uniform(1/6 * container_width, 1/4 * container_width)))
        box_heights.append(int(random.uniform(1/6 * container_height, 1/4 * container_height)))

    return list(zip(box_lengths, box_widths, box_heights))

class Container:
    def __init__(self, dimensions):
        self.dimensions = dimensions
        self.EMSs = [[np.array((0, 0, 0)), np.array(dimensions)]]
        self.load_items = []

    def update(self, box, selected_EMS, min_vol=1, min_dim=1):
        box_to_place = np.array(box)
        selected_min = np.array(selected_EMS[0])
        ems = [selected_min, selected_min + box_to_place]
        self.load_items.append(ems)

        for EMS in self.EMSs.copy():
            if self.overlapped(ems, EMS):
                self.remove_ems(EMS)

                x1, y1, z1 = EMS[0]
                x2, y2, z2 = EMS[1]
                x4, y4, z4 = ems[1]

                new_EMSs = [
                    [np.array((x4, y1, z1)), np.array((x2, y2, z2))],
                    [np.array((x1, y4, z1)), np.array((x2, y2, z2))],
                    [np.array((x1, y1, z4)), np.array((x2, y2, z2))]
                ]

                for new_EMS in new_EMSs:
                    new_box = new_EMS[1] - new_EMS[0]
                    is_valid = True

                    for other_EMS in self.EMSs:
                        if self.contained(new_EMS, other_EMS):
                            is_valid = False

                    if np.min(new_box) < min_dim:
                        is_valid = False

                    if np.prod(new_box) < min_vol:
                        is_valid = False

                    if is_valid:
                        self.EMSs.append(new_EMS)

    def overlapped(self, ems, EMS):
        return np.all(ems[1] > EMS[0]) and np.all(ems[0] < EMS[1])

    def contained(self, ems, EMS):
        return np.all(EMS[0] <= ems[0]) and np.all(ems[1] <= EMS[1])

    def remove_ems(self, ems):
        ems = list(map(tuple, ems))
        for index, EMS in enumerate(self.EMSs):
            if ems == list(map(tuple, EMS)):
                self.EMSs.pop(index)
                return

    def load(self):
        return np.sum([np.prod(item[1] - item[0]) for item in self.load_items]) / np.prod(self.dimensions)

class PlacementProcedure:
    def __init__(self, container, boxes, solution, verbose=False):
        self.container = Container(container)
        self.boxes = boxes
        self.boxes_placement_order = np.argsort(solution[:len(self.boxes)])
        self.boxes_orientation = solution[len(self.boxes):]
        self.infinity_container = []
        self.verbose = verbose
        self.placement()

    def placement(self):
        items_sorted = [self.boxes[i] for i in self.boxes_placement_order]

        for i, box in enumerate(items_sorted):
            selected_EMS = self.distance_to_top_front_right_corner(box)

            if selected_EMS is None:
                self.infinity_container.append(box)
            else:
                box_orientation = self.select_box_orientation(self.boxes_orientation[i], box, selected_EMS)
                min_vol, min_dim = self.get_minimum_dimension_and_volume(items_sorted[i + 1:])
                self.container.update(self.orient(box, box_orientation), selected_EMS, min_vol, min_dim)

    def distance_to_top_front_right_corner(self, box):
        max_dist = -1
        selected_EMS = None

        for EMS in self.container.EMSs:
            D, W, H = self.container.dimensions
            for direction in [1, 2, 3, 4, 5, 6]:
                d, w, h = self.orient(box, direction)
                if self.fitin((d, w, h), EMS):
                    x, y, z = EMS[0]
                    distance = pow(D - x - d, 2) + pow(W - y - w, 2) + pow(H - z - h, 2)

                    if distance > max_dist:
                        max_dist = distance
                        selected_EMS = EMS

        return selected_EMS

    def orient(self, box, box_orientation=1):
        d, w, h = box
        orientations = {
            1: (d, w, h), 2: (d, h, w), 3: (w, d, h),
            4: (w, h, d), 5: (h, d, w), 6: (h, w, d)
        }
        return orientations[box_orientation]

    def select_box_orientation(self, box_orientation, box, EMS):
        box_orientations = [
            direction for direction in [1, 2, 3, 4, 5, 6]
            if self.fitin(self.orient(box, direction), EMS)
        ]
        index = math.ceil(box_orientation * len(box_orientations)) - 1
        return box_orientations[index]

    def fitin(self, box, EMS):
        for d in range(3):
            if box[d] > EMS[1][d] - EMS[0][d]:
                return False
        return True

    def get_minimum_dimension_and_volume(self, remaining_boxes):
        if not remaining_boxes:
            return 0, 0

        min_vol = min(np.prod(box) for box in remaining_boxes)
        min_dim = min(np.min(box) for box in remaining_boxes)
        return min_vol, min_dim

    def evaluate(self):
        containers_load = self.container.load()
        num_infinity_boxes = len(self.infinity_container)
        total_boxes = len(self.boxes)
        infinity_penalty = (num_infinity_boxes / total_boxes) * BOXES_OUT_OF_CONTAINER_PENALTY_MULTIPLIER if total_boxes > 0 else 0
        return containers_load + infinity_penalty

class Resolver:
    def __init__(self, container, boxes, num_generations=200, num_individuals=120, num_elites=12,
                 tournament_size=6, mutation_rate=0.1, crossover_rate=0.7):
        self.container = container
        self.boxes = boxes
        self.num_generations = num_generations
        self.num_individuals = num_individuals
        self.num_gene = 2 * len(boxes)
        self.num_elites = num_elites
        self.tournament_size = tournament_size
        self.mutation_rate = mutation_rate
        self.crossover_rate = crossover_rate

        self.solution = None
        self.best_fitness = -1

    def cal_fitness(self, population):
        fitness_list = []
        for solution in population:
            decoder = PlacementProcedure(self.container, self.boxes, solution)
            fitness_list.append(decoder.evaluate())
        return fitness_list

    def tournament_selection(self, population, fitness_list):
        selected = []
        for _ in range(self.num_individuals - self.num_elites):
            tournament_indices = np.random.choice(len(population), self.tournament_size, replace=False)
            tournament_fitness = [fitness_list[i] for i in tournament_indices]
            winner_index = tournament_indices[np.argmin(tournament_fitness)]
            selected.append(population[winner_index])
        return np.array(selected)

    def one_point_crossover(self, parent1, parent2):
        if random.random() < self.crossover_rate:
            crossover_point = random.randint(1, self.num_gene - 1)
            child = np.concatenate((parent1[:crossover_point], parent2[crossover_point:]))
        else:
            child = parent1.copy()
        return child

    def mutate(self, individual):
        for gene in range(self.num_gene):
            if random.random() < self.mutation_rate:
                individual[gene] = np.random.uniform(0, 1)
        return individual

    def elitism(self, population, fitness_list):
        sorted_indices = np.argsort(fitness_list)
        elites = population[sorted_indices[:self.num_elites]]
        return elites

    def fit(self, patience=10, verbose=False, epsilon=1e-3):
        population = np.random.uniform(0, 1, size=(self.num_individuals, self.num_gene))
        fitness_list = self.cal_fitness(population)

        if verbose:
            print("Starting population best: ", min(fitness_list))

        best_fitness = np.min(fitness_list)
        best_solution = population[np.argmin(fitness_list)]
        best_iter = 0

        for gen_num in range(self.num_generations):
            if gen_num - best_iter > patience:
                if verbose:
                    print(f"Early stopping at generation {gen_num}")
                break

            elites = self.elitism(population, fitness_list)

            selected_parents = self.tournament_selection(population, fitness_list)

            offsprings = []
            for i in range(0, len(selected_parents) - 1, 2):
                parent1, parent2 = selected_parents[i], selected_parents[i + 1]
                child1 = self.one_point_crossover(parent1, parent2)
                child2 = self.one_point_crossover(parent2, parent1)
                offsprings.append(child1)
                offsprings.append(child2)

            offsprings = [self.mutate(child) for child in offsprings]

            population = np.concatenate((elites, offsprings[:self.num_individuals - self.num_elites]))
            fitness_list = self.cal_fitness(population)

            for index, fitness in enumerate(fitness_list):
                if fitness < best_fitness:
                    if fitness < best_fitness - epsilon:
                        best_iter = gen_num

                    best_fitness = fitness
                    best_solution = population[index]

            if verbose:
                print(f"Generation {gen_num} - Best Fitness: {best_fitness}")

        self.best_fitness = best_fitness
        self.solution = best_solution