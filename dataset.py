from Box import Box
from Container import Container
from typing import List

class Dataset:
    def __init__(self, container : Container, items: List[Box]):
        self.container : Container= container
        self.items = items

small_items = [
    Box(3, 4, 2), Box(2, 2, 3), Box(2, 2, 2), Box(1, 2, 3)
]

small_dataset = Dataset(
    container=Container(20, 10, 4),
    items=small_items
)

medium_items = [
    Box(3, 4, 2), Box(2, 2, 3), Box(2, 2, 2), Box(1, 2, 3),
    Box(5, 5, 3), Box(6, 4, 3), Box(4, 3, 2), Box(3, 2, 4),
    Box(3, 4, 3), Box(6, 5, 2)
]

medium_dataset = Dataset(
    container=Container(20, 10, 4),
    items=medium_items
)

full_container_items = [
    Box(10, 10, 2), Box(10, 10, 2), Box(10, 5, 2), Box(10, 5, 2),
    Box(5, 5, 4), Box(5, 5, 4), Box(5, 5, 4), Box(5, 5, 4),
    Box(5, 5, 2), Box(5, 5, 2), Box(5, 5, 2), Box(5, 5, 2),
    Box(5, 5, 2), Box(5, 5, 2)
]

full_container_dataset = Dataset(
    container=Container(10, 10, 10),
    items=full_container_items
)

cube = [Box(10, 10, 1)] * 10

cube_dataset = Dataset(
    container=Container(10, 10, 10),
    items=cube
)

items = [
    Box(10, 10, 10) for _ in range(10)
]

items_10_10_10 = Dataset(
    container=Container(20, 20, 20),
    items=items
)
