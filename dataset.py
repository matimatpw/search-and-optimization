from Box import Box
from Container import Container
from typing import List

class Dataset:
    def __init__(self, container: Container, items: List[Box]):
        self.container: Container = container
        self.items = items

    @property
    def len(self):
        return len(self.items)

def create_dataset(container_dimensions: tuple, item_dimensions: List[tuple], count: int = 1) -> Dataset:
    """
    Utility function to create a dataset with the provided container and box dimensions.
    :param container_dimensions: Tuple representing the container dimensions (width, height, depth).
    :param item_dimensions: List of tuples representing the dimensions of the boxes to be added in the dataset.
    :param count: The number of times to repeat each box (default is 1).
    :return: Dataset object containing the container and the boxes.
    """
    container = Container(*container_dimensions)
    items = [Box(*dim) for dim in item_dimensions for _ in range(count)]
    return Dataset(container=container, items=items)


small_items_dimensions = [
    (3, 4, 2), (2, 2, 3), (2, 2, 2), (1, 2, 3)
]

medium_items_dimensions = [
    (3, 4, 2), (2, 2, 3), (2, 2, 2), (1, 2, 3),
    (5, 5, 3), (6, 4, 3), (4, 3, 2), (3, 2, 4),
    (3, 4, 3), (6, 5, 2)
]

full_container_items_dimensions = [
    (10, 10, 2), (10, 10, 2), (10, 5, 2), (10, 5, 2),
    (5, 5, 4), (5, 5, 4), (5, 5, 4), (5, 5, 4),
    (5, 5, 2), (5, 5, 2), (5, 5, 2), (5, 5, 2),
    (5, 5, 2), (5, 5, 2)
]

cube_items_dimensions = [(10, 10, 1)] * 10  
items_10_10_10_dimensions = [(10, 10, 10)] * 10


small_dataset = create_dataset(
    container_dimensions=(20, 10, 4),
    item_dimensions=small_items_dimensions
)

medium_dataset = create_dataset(
    container_dimensions=(20, 10, 4),
    item_dimensions=medium_items_dimensions
)

full_container_dataset = create_dataset(
    container_dimensions=(10, 10, 10),
    item_dimensions=full_container_items_dimensions
)

cube_dataset = create_dataset(
    container_dimensions=(10, 10, 10),
    item_dimensions=cube_items_dimensions
)

items_10_10_10_dataset = create_dataset(
    container_dimensions=(20, 20, 20),
    item_dimensions=items_10_10_10_dimensions
)
