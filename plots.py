import matplotlib.pyplot as plt
from Solver import Solver
from Parameters import Parameters
from dataset import Dataset
import os
import numpy as np
import enum


class PlotType(enum.Enum):
    FIT_CONTAINERS = "fitted_containers"
    GENERATIONS = "generations"


class Plotter:
    def __init__(self, dataset: Dataset, prefix="plots/"):
        self.dataset = dataset
        self.prefix = prefix

    def plot_parameter_vs_metric(
        self,
        param_range,
        param_name: str,
        plot_type: PlotType,
        filename_suffix: str = "",
    ):
        """
        Plots a graph for the relationship between a parameter and a specified metric (e.g., number of fitted containers, generations).

        param_range: The range of parameter values (e.g., population size, generations).
        param_name: The name of the parameter (e.g., 'population_size', 'generations').
        plot_type: The type of plot to generate (either 'fitted_containers' or 'generations').
        filename_suffix: An optional suffix to append to the plot filename for better differentiation.
        """
        x_values = []
        y_values = []

        for param_value in param_range:
            print(f"Running algorithm with {param_name} = {param_value}...")
            params = Parameters(**{param_name: param_value})
            solver = Solver(dataset=self.dataset, parameters=params)

            *_, best_fitness, generations = solver.run_algorithm()

            x_values.append(param_value)
            if plot_type == PlotType.FIT_CONTAINERS:
                y_values.append(best_fitness)
            elif plot_type == PlotType.GENERATIONS:
                y_values.append(generations)

        if plot_type == PlotType.FIT_CONTAINERS:
            plot_title = f"{param_name.replace('_', ' ').title()} vs Fitted Containers"
            ylabel = "Number of Containers Fitted"
        elif plot_type == PlotType.GENERATIONS:
            plot_title = f"{param_name.replace('_', ' ').title()} vs Generations"
            ylabel = "Number of Generations"

        plt.plot(x_values, y_values, marker="o", linestyle="-", color="b")
        plt.title(plot_title)
        plt.xlabel(param_name.replace("_", " ").title())
        plt.ylabel(ylabel)
        plt.grid(True)

        filename = f"{param_name}_{plot_type.value}{filename_suffix}.png"
        output_path = os.path.join(self.prefix, filename)
        os.makedirs(os.path.dirname(output_path), exist_ok=True)

        # plt.savefig(output_path)
        # print(f"Plot saved to {output_path}")
        plt.show()
        # plt.close()
