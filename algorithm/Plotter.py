import random
import numpy as np
import pandas as pd
import plotly.graph_objects as go
from itertools import combinations

from Resolver import PlacementProcedure


class Plotter:
    def __init__(self, V=(100, 100, 100), alpha=0.7):
        self.V = V
        self.alpha = alpha
        self.boxes_num = 0
        self.fig = go.Figure()
        self.boxes_df = pd.DataFrame(columns=['min_coord', 'max_coord'])


    def add_box(self, v1, v2):
        min_coord = np.array(list(v1))
        max_coord = np.array(list(v2))

        color2 = "rgb({},{},{})".format(random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))

        vertices_x = [min_coord[1], max_coord[1], max_coord[1], min_coord[1], min_coord[1], max_coord[1], max_coord[1], min_coord[1]]
        vertices_y = [min_coord[0], min_coord[0], max_coord[0], max_coord[0], min_coord[0], min_coord[0], max_coord[0], max_coord[0]]
        vertices_z = [min_coord[2], min_coord[2], min_coord[2], min_coord[2], max_coord[2], max_coord[2], max_coord[2], max_coord[2]]

        triangles = [
            (0, 1, 2),
            (0, 2, 3),
            (4, 5, 6),
            (4, 6, 7),
            (0, 1, 5),
            (0, 5, 4),
            (2, 3, 7),
            (2, 7, 6),
            (0, 3, 7),
            (0, 7, 4),
            (1, 2, 6),
            (1, 6, 5),
        ]

        self.fig.add_trace(
            go.Mesh3d(
                x=vertices_x,
                y=vertices_y,
                z=vertices_z,
                i=[t[0] for t in triangles],
                j=[t[1] for t in triangles],
                k=[t[2] for t in triangles],
                opacity=self.alpha,
                color=color2,
                flatshading=True,
            )
        )

        edges = [
            (0, 1), (1, 2),(2, 3),
            (3, 0), (4, 5), (5, 6),
            (6, 7), (7, 4), (0, 4),
            (1, 5), (2, 6), (3, 7),
        ]

        for edge in edges:
            self.fig.add_trace(
                go.Scatter3d(
                    x=[vertices_x[edge[0]], vertices_x[edge[1]]],
                    y=[vertices_y[edge[0]], vertices_y[edge[1]]],
                    z=[vertices_z[edge[0]], vertices_z[edge[1]]],
                    mode="lines",
                    line=dict(color="black", width=2),
                    showlegend=False,
                )
            )

        self.boxes_df.loc[self.boxes_num] = {
            'min_coord': min_coord,
            'max_coord': max_coord,
        }
        self.boxes_num += 1

    def findOverlapping(self, verbose=True):
        isOverlapped = False
        for A, B in combinations(range(self.boxes_num), 2):
            if self.intersection(A, B):
                isOverlapped = True
                if verbose:
                    print(f'Box {A} overlapped with box {B}.')
        if not isOverlapped:
            print('No overlapping boxes.')
        return

    def intersection(self, A, B):
        A1, A2 = self.boxes_df.loc[A, ['min_coord', 'max_coord']].apply(lambda x: np.array(x))
        B1, B2 = self.boxes_df.loc[B, ['min_coord', 'max_coord']].apply(lambda x: np.array(x))

        if np.all(A2 > B1) and np.all(A1 < B2):
            return True
        return False

    def show(self):
        self.fig.update_layout(
            title="3D Bin Packing Visualization with Overlap Highlighting",
            scene=dict(
                xaxis=dict(range=[0, self.V[1]]),
                yaxis=dict(range=[0, self.V[0]]),
                zaxis=dict(range=[0, self.V[2]]),
                aspectmode="auto",
            ),
            margin=dict(l=0, r=0, b=0, t=40),
            scene_camera=dict(eye=dict(x=1.5, y=1.5, z=1.5))
        )
        self.fig.show()

    def save_to_html(self, filename="packing_visualization.html"):
        """Saves the 3D visualization to an HTML file."""
        self.fig.write_html(filename)
        print(f"Visualization saved to {filename}")


def visualize_packing(decoder: PlacementProcedure, container_dimensions, identifier="_"):
    print(f"Visualizing packing for {identifier}")
    container = Plotter(V=container_dimensions)
    for position, dims in decoder.container.load_items:
        container.add_box(position, dims)
    print("Container 1: ", len(decoder.container.load_items))
    container.findOverlapping()
    container.show()



def visualize_packing_save(decoder: PlacementProcedure, container_dimensions, identifier=""):
    print(f"Visualizing packing for {identifier}")
    container = Plotter(V=container_dimensions)
    for position, dims in decoder.container.load_items:
        container.add_box(position, dims)
    print("Container 1: ", len(decoder.container.load_items))
    container.findOverlapping()
    container.save_to_html(f"packing_visualization_{identifier}.html")
