from dataclasses import dataclass

# NOT DATACLASS
@dataclass
class Parameters:
    """
    Data class to store the parameters of the genetic algorithm
    population_size: int - represents the size of the population
    generations: int - represents the number of generations
    mutation_rate: float - represents the mutation rate
    crossover_rate: float - represents the crossover rate
    elite_selection_amount: int - represents the number of elite individuals to select
    maximum_mutation_distance: int - represents the maximum distance for a mutation
    """
    population_size : int =  100
    generations : int = 1000
    mutation_rate : float = 0.05
    crossover_rate : float = 0.75
    elite_selection_amount : int = 8
    maximum_mutation_distance : int = 20