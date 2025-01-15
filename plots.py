import matplotlib.pyplot as plt
from Solver import Solver
from Parameters import Parameters
from dataset import Dataset
import os
import time

class Plotter:
    def __init__(self, dataset: Dataset, prefix="plots/"):
        self.dataset = dataset
        self.prefix = prefix

    def plot_population_vs_fitted_containers(self, population_size_range, filename="population_vs_fitted_containers"):
        """
        Plots a graph for the relationship between population_size and 
        the number of containers fitted using the genetic algorithm solver.
        """
        x_values = []
        y_values = []

        for population_size in population_size_range:
            params = Parameters(population_size=population_size)
            solver = Solver(dataset=self.dataset, parameters=params)
            
            best_chromosome, best_fitness = solver.run_algorithm()
            x_values.append(population_size)
            y_values.append(best_fitness)  

        plt.plot(x_values, y_values, marker='o', linestyle='-', color='b')
        plt.title("Population Size vs Fitted Containers")
        plt.xlabel("Population Size")
        plt.ylabel("Number of Containers Fitted")
        plt.grid(True)
        output_path = self.prefix + filename + ".png"
        os.makedirs(os.path.dirname(self.prefix), exist_ok=True)
        plt.savefig(output_path)
        print(f"Plot saved to {output_path}")
        plt.close()
