import matplotlib.pyplot as plt
from Solver import Solver
from Parameters import Parameters
from dataset import Dataset
import os
import numpy as np
import enum
from typing import Union, List


class PlotType(enum.Enum):
    FIT_CONTAINERS = "fitted_containers"
    GENERATIONS = "generations"


class Plotter:
    def __init__(self, dataset: Union[Dataset, List[Dataset]], prefix="plots/"):
        self.datasets = dataset if isinstance(dataset, list) else [dataset]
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
        avg_y_values = []

        for param_value in param_range:
            print(f"Running plotter with {param_name} = {param_value}...")

            y_values_for_param = []

            for ds in self.datasets:
                print(f"Running algorithm for dataset {ds} ...")
                params = Parameters(**{param_name: param_value})
                print(ds)
                solver = Solver(dataset=ds, parameters=params)

                *_, best_fitness, generations = solver.run_algorithm()

                if plot_type == PlotType.FIT_CONTAINERS:
                    y_values_for_param.append(best_fitness)
                elif plot_type == PlotType.GENERATIONS:
                    y_values_for_param.append(generations)

            avg_y_value = np.mean(y_values_for_param)
            avg_y_values.append(avg_y_value)
            x_values.append(param_value)

        if plot_type == PlotType.FIT_CONTAINERS:
            plot_title = f"{param_name.replace('_', ' ').title()} vs Fitted Containers"
            ylabel = "Average Number of Containers Fitted"
        elif plot_type == PlotType.GENERATIONS:
            plot_title = f"{param_name.replace('_', ' ').title()} vs Generations"
            ylabel = "Average Number of Generations"

        plt.plot(x_values, avg_y_values, marker="o", linestyle="-", color="b")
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
