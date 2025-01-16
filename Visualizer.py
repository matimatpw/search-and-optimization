import plotly.graph_objects as go
import random
from typing import List
from Container import Container
from Item import Item
import os
from datetime import datetime as dt


class Visualizer:

    def __init__(self, container: Container, info: str = ""):
        self.container_width = container.width
        self.container_height = container.height
        self.container_depth = container.depth
        self.path_prefix = "visualizations/"
        self.info = info
        self.name = "_"+container.name
        # print(container.name)

    def visualize_packing_3d(self, items: List[Item], *, filename: str = "visualize"):
        fig = go.Figure()

        fig.add_trace(
            go.Mesh3d(
                x=[
                    0,
                    self.container_width,
                    self.container_width,
                    0,
                    0,
                    0,
                    self.container_width,
                    self.container_width,
                ],
                y=[
                    0,
                    0,
                    self.container_height,
                    self.container_height,
                    0,
                    self.container_height,
                    self.container_height,
                    0,
                ],
                z=[
                    0,
                    0,
                    0,
                    0,
                    self.container_depth,
                    self.container_depth,
                    self.container_depth,
                    self.container_depth,
                ],
                opacity=0.1,
                color="gray",
            )
        )

        for item in items:
            x, y, z = item.position
            item_width, item_height, item_depth = item.size
            rot = item.rotation

            if rot == 90:
                item_width, item_height = item_height, item_width

            vertices_x = [
                x,
                x + item_width,
                x + item_width,
                x,
                x,
                x + item_width,
                x + item_width,
                x,
            ]
            vertices_y = [
                y,
                y,
                y + item_height,
                y + item_height,
                y,
                y,
                y + item_height,
                y + item_height,
            ]
            vertices_z = [
                z,
                z,
                z,
                z,
                z + item_depth,
                z + item_depth,
                z + item_depth,
                z + item_depth,
            ]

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

            random_color = "rgb({},{},{})".format(
                random.randint(0, 255), random.randint(0, 255), random.randint(0, 255)
            )

            fig.add_trace(
                go.Mesh3d(
                    x=vertices_x,
                    y=vertices_y,
                    z=vertices_z,
                    i=[t[0] for t in triangles],
                    j=[t[1] for t in triangles],
                    k=[t[2] for t in triangles],
                    opacity=0.7,
                    color=random_color,
                    flatshading=True,
                )
            )

            edges = [
                (0, 1),
                (1, 2),
                (2, 3),
                (3, 0),
                (4, 5),
                (5, 6),
                (6, 7),
                (7, 4),
                (0, 4),
                (1, 5),
                (2, 6),
                (3, 7),
            ]

            for edge in edges:
                fig.add_trace(
                    go.Scatter3d(
                        x=[vertices_x[edge[0]], vertices_x[edge[1]]],
                        y=[vertices_y[edge[0]], vertices_y[edge[1]]],
                        z=[vertices_z[edge[0]], vertices_z[edge[1]]],
                        mode="lines",
                        line=dict(color="black", width=2),
                        showlegend=False,
                    )
                )

            fig.add_trace(
                go.Scatter3d(
                    x=[x + item_width / 2],
                    y=[y + item_height / 2],
                    z=[z + item_depth / 2],
                    text=[f"Item {item.id}"],
                    mode="text",
                    showlegend=False,
                )
            )

        fig.update_layout(
            title="3D Bin Packing Visualization",
            scene=dict(
                xaxis=dict(range=[0, self.container_width]),
                yaxis=dict(range=[0, self.container_height]),
                zaxis=dict(range=[0, self.container_depth]),
                aspectmode="auto",
            ),
            margin=dict(l=0, r=0, b=0, t=40),
            scene_camera=dict(eye=dict(x=1.5, y=1.5, z=1.5)),
        )

        output_path = self.path_prefix + filename + self.info + self.name + ".html"

        os.makedirs(os.path.dirname(output_path), exist_ok=True)

        fig.write_html(output_path)
