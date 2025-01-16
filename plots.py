import matplotlib.pyplot as plt
from Item import Item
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
        REPETITIONS_PER_PARAMETER_VALUE = 10
        x_values = []
        y_values = []

        for param_value in param_range:
            print(f"Running plotter with {param_name} = {param_value}...")

            y_values_for_param = []

            for ds in self.datasets:
                print(f"Running algorithm for dataset {ds} ...")
                params = Parameters(**{param_name: param_value})
                print(ds)
                solver = Solver(dataset=ds, parameters=params)

            avg_containers_packed = 0
            avg_generations = 0
            for _ in range(REPETITIONS_PER_PARAMETER_VALUE):
                best_chromosome, _, generations = solver.run_algorithm()

                avg_generations += generations

                all_items = []
                for i, (x, y, z, rot) in enumerate(best_chromosome):
                    new_item = Item(i + 1, (x, y, z), rot, self.dataset.items[i])
                    all_items.append(new_item)

                avg_containers_packed += len(Solver.filter_overlapping_items(all_items))


                avg_containers_packed = avg_containers_packed / REPETITIONS_PER_PARAMETER_VALUE
                avg_generations = avg_generations / REPETITIONS_PER_PARAMETER_VALUE


            avg_y_value = np.mean(y_values_for_param)
            y_values.append(avg_y_value)
            x_values.append(param_value)
            if plot_type == PlotType.FIT_CONTAINERS:
                y_values.append(avg_containers_packed)
            elif plot_type == PlotType.GENERATIONS:
                y_values.append(generations)

        if plot_type == PlotType.FIT_CONTAINERS:
            plot_title = f"{param_name.replace('_', ' ').title()} vs Packed Containers"
            ylabel = "Number of Containers Packed"
        elif plot_type == PlotType.GENERATIONS:
            plot_title = f"{param_name.replace('_', ' ').title()} vs Generations"
            ylabel = "Average Number of Generations"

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
