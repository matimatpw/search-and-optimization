from Box import Box
from typing import List, Union


class Container:
    """
    Container class to hold boxes

    Attributes:
    width (int): Width of the container
    height (int): Height of the container
    depth (int): Depth of the container
    boxes (list): List of boxes in the container
    """

    def __init__(self, width, height, depth, boxed: List[Union[Box, List]] = [], name=None):
        self.width = width
        self.height = height
        self.depth = depth
        self.boxes = []
        self.name = name if name else ""
