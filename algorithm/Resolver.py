import math
import copy
import random
import numpy as np

MAXIMUM_HANDLED_VOLUME_DIMENSION = 10000000
UNPACKABLE = 100000

def generateInstances(N = 20, m = 10, V = (100,100,100)):
    def get_random_value(lower, upper):
        value = random.uniform(lower, upper)
        return int(value) if value >= 1 else 1

    L, W, H = V
    p = []
    q = []
    r = []
    for _ in range(N):
        p.append(get_random_value(1/6*L, 1/4*L))
        q.append(get_random_value(1/6*W, 1/4*W))
        r.append(get_random_value(1/6*H, 1/4*H))

    L = [L]*m
    W = [W]*m
    H = [H]*m
    return range(N), range(m), p, q, r, L, W, H

def generateInputs(N, m, V):
    N, M, p, q, r, L, W, H = generateInstances(N, m, V)
    inputs = {'v':list(zip(p, q, r)), 'V':list(zip(L, W, H))}
    return inputs


class Bin():
    def __init__(self, V, verbose=False):
        self.dimensions = V
        self.EMSs = [[np.array((0,0,0)), np.array(V)]]
        self.load_items = []

    def __getitem__(self, index):
        return self.EMSs[index]

    def __len__(self):
        return len(self.EMSs)

    def update(self, box, selected_EMS, min_vol = 1, min_dim = 1, verbose=False):

        boxToPlace = np.array(box)
        selected_min = np.array(selected_EMS[0])
        ems = [selected_min, selected_min + boxToPlace]
        self.load_items.append(ems)

        for EMS in self.EMSs.copy():
            if self.overlapped(ems, EMS):

                self.eliminate(EMS)

                x1, y1, z1 = EMS[0]
                x2, y2, z2 = EMS[1]
                x3, y3, z3 = ems[0]
                x4, y4, z4 = ems[1]
                new_EMSs = [
                    [np.array((x4, y1, z1)), np.array((x2, y2, z2))],
                    [np.array((x1, y4, z1)), np.array((x2, y2, z2))],
                    [np.array((x1, y1, z4)), np.array((x2, y2, z2))]
                ]


                for new_EMS in new_EMSs:
                    new_box = new_EMS[1] - new_EMS[0]
                    isValid = True

                    for other_EMS in self.EMSs:
                        if self.inscribed(new_EMS, other_EMS):
                            isValid = False

                    if np.min(new_box) < min_dim:
                        isValid = False

                    if np.product(new_box) < min_vol:
                        isValid = False

                    if isValid:
                        self.EMSs.append(new_EMS)

        if verbose:
            print('\nEnd:')
            print('EMSs:', list(map( lambda x : list(map(tuple,x)), self.EMSs)))

    def overlapped(self, ems, EMS):
        if np.all(ems[1] > EMS[0]) and np.all(ems[0] < EMS[1]):
            return True
        return False

    def inscribed(self, ems, EMS):
        if np.all(EMS[0] <= ems[0]) and np.all(ems[1] <= EMS[1]):
            return True
        return False

    def eliminate(self, ems):
        ems = list(map(tuple, ems))
        for index, EMS in enumerate(self.EMSs):
            if ems == list(map(tuple, EMS)):
                self.EMSs.pop(index)
                return

    def get_EMSs(self):
        return list(map( lambda x : list(map(tuple,x)), self.EMSs))

    def load(self):
        return np.sum([ np.product(item[1] - item[0]) for item in self.load_items]) / np.product(self.dimensions)

class PlacementProcedure():
    def __init__(self, inputs, solution, verbose=False):
        self.Bins = [Bin(V) for V in inputs['V']]
        self.boxes = inputs['v']
        self.BPS = np.argsort(solution[:len(self.boxes)])
        self.VBO = solution[len(self.boxes):]
        self.num_opend_bins = 1

        self.verbose = verbose
        self.unpackable = False
        self.placement()


    def placement(self):
        items_sorted = [self.boxes[i] for i in self.BPS]

        for i, box in enumerate(items_sorted):
            if self.verbose:
                print('Select Box:', box)

            selected_bin = None
            selected_EMS = None
            for k in range(self.num_opend_bins):
                EMS = self.DFTRC_2(box, k)

                if EMS is not None:
                    selected_bin = k
                    selected_EMS = EMS
                    break

            if selected_bin is None:
                self.num_opend_bins += 1
                selected_bin = self.num_opend_bins - 1
                if self.num_opend_bins > len(self.Bins):
                    self.unpackable = True

                    if self.verbose:
                        print('No more bin to open.')
                    return

                selected_EMS = self.Bins[selected_bin].EMSs[0]
                if self.verbose:
                    print('No available bin... open new bin', selected_bin)

            if self.verbose:
                print('Select EMS:', list(map(tuple, selected_EMS)))

            box_orientation = self.selecte_box_orientaion(self.VBO[i], box, selected_EMS)
            min_vol, min_dim = self.elimination_rule(items_sorted[i+1:])
            self.Bins[selected_bin].update(self.orient(box, box_orientation), selected_EMS, min_vol, min_dim)


    def DFTRC_2(self, box, k):
        maxDist = -1
        selectedEMS = None

        for EMS in self.Bins[k].EMSs:
            D, W, H = self.Bins[k].dimensions
            for direction in [1,2,3,4,5,6]:
                d, w, h = self.orient(box, direction)
                if self.fitin((d, w, h), EMS):
                    x, y, z = EMS[0]
                    distance = pow(D-x-d, 2) + pow(W-y-w, 2) + pow(H-z-h, 2)

                    if distance > maxDist:
                        maxDist = distance
                        selectedEMS = EMS
        return selectedEMS

    def orient(self, box, box_orientation=1):
        d, w, h = box
        if box_orientation == 1:
            return (d, w, h)
        elif box_orientation == 2:
            return (d, h, w)
        elif box_orientation == 3:
            return (w, d, h)
        elif box_orientation == 4:
            return (w, h, d)
        elif box_orientation == 5:
            return (h, d, w)
        elif box_orientation == 6:
            return (h, w, d)

    def selecte_box_orientaion(self, VBO, box, EMS):
        box_orientations = []
        for direction in [1,2,3,4,5,6]:
            if self.fitin(self.orient(box, direction), EMS):
                box_orientations.append(direction)

        selectedBO = box_orientations[math.ceil(VBO*len(box_orientations))-1]

        return selectedBO

    def fitin(self, box, EMS):
        for d in range(3):
            if box[d] > EMS[1][d] - EMS[0][d]:
                return False
        return True

    def elimination_rule(self, remaining_boxes):
        if len(remaining_boxes) == 0:
            return 0, 0

        min_vol = MAXIMUM_HANDLED_VOLUME_DIMENSION
        min_dim = MAXIMUM_HANDLED_VOLUME_DIMENSION
        for box in remaining_boxes:
            dim = np.min(box)
            if dim < min_dim:
                min_dim = dim

            vol = np.product(box)
            if vol < min_vol:
                min_vol = vol
        return min_vol, min_dim


    def evaluate(self):
        if self.unpackable:
            return UNPACKABLE

        leastLoad = 1
        for k in range(self.num_opend_bins):
            load = self.Bins[k].load()
            if load < leastLoad:
                leastLoad = load
        return self.num_opend_bins + leastLoad%1


class Resolver():
    def __init__(self, inputs, num_generations = 200, num_individuals=120, num_elites = 12, num_mutants = 18, eliteCrossProb = 0.7):
        self.inputs = copy.deepcopy(inputs)

        self.num_generations = num_generations
        self.num_individuals = num_individuals
        self.num_gene = 2*len(inputs['v'])
        self.num_elites = num_elites
        self.num_mutants = num_mutants
        self.eliteCrossProb = eliteCrossProb

        self.used_bins = -1
        self.solution = None
        self.best_fitness = -1

    def cal_fitness(self, population):
        fitness_list = []

        for solution in population:
            decoder = PlacementProcedure(self.inputs, solution)
            fitness_list.append(decoder.evaluate())
        return fitness_list

    def partition(self, population, fitness_list):
        sorted_indexs = np.argsort(fitness_list)
        elites = population[sorted_indexs[:self.num_elites]]
        not_elites = population[sorted_indexs[self.num_elites:]]
        return elites, not_elites

    def crossover(self, elite, non_elite):
        return [elite[gene] if np.random.uniform(low=0.0, high=1.0) < self.eliteCrossProb else non_elite[gene] for gene in range(self.num_gene)]

    def mating(self, elites, non_elites):
        num_offspring = self.num_individuals - self.num_elites - self.num_mutants
        return [self.crossover(random.choice(elites), random.choice(non_elites)) for i in range(num_offspring)]

    def mutants(self):
        return np.random.uniform(low=0.0, high=1.0, size=(self.num_mutants, self.num_gene))

    def fit(self, patient = 10, verbose = False):
        population = np.random.uniform(low=0.0, high=1.0, size=(self.num_individuals, self.num_gene))
        fitness_list = self.cal_fitness(population)

        if verbose:
            print('\nInitial Population:')
            print('  ->  shape:', population.shape)
            print('  ->  Best Fitness:', max(fitness_list))

        best_fitness = np.min(fitness_list)
        best_solution = population[np.argmin(fitness_list)]

        best_iter = 0
        for gen_num in range(self.num_generations):

            if gen_num - best_iter > patient:
                if verbose:
                    print('Early stop at iter', gen_num, '(timeout)')
                break

            elites, non_elites = self.partition(population, fitness_list)
            offsprings = self.mating(elites, non_elites)
            mutants = self.mutants()

            population = np.concatenate((elites, mutants, offsprings), axis=0)
            fitness_list = self.cal_fitness(population)

            for index, fitness in enumerate(fitness_list):
                if fitness < best_fitness:
                    best_iter = gen_num
                    best_fitness = fitness
                    best_solution = population[index]

            if verbose:
                print("Generation :", gen_num, ' \t(Best Fitness:', best_fitness,')')

        self.used_bins = math.floor(best_fitness)
        self.best_fitness = best_fitness
        self.solution = best_solution

