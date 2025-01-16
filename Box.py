from typing import NamedTuple


class Box(NamedTuple):
    """
    Box class to hold the dimensions of a box
    width (int): Width of the box
    height (int): Height of the box
    depth (int): Depth of the box
    """

    width: int
    height: int
    depth: int
