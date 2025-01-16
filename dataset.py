import random
from Box import Box
from Container import Container
from typing import List


class Dataset:
    def __init__(self, container: Container, items: List[Box]):
        self.container: Container = container
        self.items = sorted(items, key=lambda x: (x[2], x[1], x[0]))

    @property
    def len(self):
        return len(self.items)
    
    def __str__(self):
        return f"{self.container} \n Items: {self.items.__len__()}"


def create_dataset(
    container_dimensions: tuple, item_dimensions: List[tuple], count: int = 1
) -> Dataset:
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


def generate_exact_dataset(container_size, item_size_range=(1, 4)):
    """
    Generate a dataset for a 3D bin packing problem where items exactly fill the container.

    :param container_size: Tuple (width, height, depth) representing the container dimensions.
    :param item_size_range: Tuple (min_size, max_size) defining the range for generated cuboid dimensions.
    :return: A list of cuboids with dimensions that perfectly fit the container.
    """
    container_volume = container_size[0] * container_size[1] * container_size[2]
    cuboids = []

    total_volume = 0
    min_size, max_size = item_size_range

    while total_volume < container_volume:
        cuboid_width = random.randint(min_size, max_size)
        cuboid_height = random.randint(min_size, max_size)
        cuboid_depth = random.randint(min_size, max_size)

        cuboid_volume = cuboid_width * cuboid_height * cuboid_depth

        if total_volume + cuboid_volume <= container_volume:
            cuboids.append((cuboid_width, cuboid_height, cuboid_depth))
            total_volume += cuboid_volume

    print(len(cuboids))
    return cuboids




container_size = (20, 20, 20)
full_set = generate_exact_dataset(container_size, (1, 7))

FILLED_DATASET = create_dataset(
    container_dimensions=container_size,
    item_dimensions=full_set
)

small_items_dimensions = [(3, 4, 2), (2, 2, 3), (2, 2, 2), (1, 2, 3)]

medium_items_dimensions = [
    (3, 4, 2),
    (2, 2, 3),
    (2, 2, 2),
    (1, 2, 3),
    (5, 5, 3),
    (6, 4, 3),
    (4, 3, 2),
    (3, 2, 4),
    (3, 4, 3),
    (6, 5, 2),
]

full_container_items_dimensions = [
    (10, 10, 2),
    (10, 10, 2),
    (10, 5, 2),
    (10, 5, 2),
    (5, 5, 4),
    (5, 5, 4),
    (5, 5, 4),
    (5, 5, 4),
    (5, 5, 2),
    (5, 5, 2),
    (5, 5, 2),
    (5, 5, 2),
    (5, 5, 2),
    (5, 5, 2),
]

cube_items_dimensions = [(10, 10, 1)] * 10
items_10_10_10_dimensions = [(10, 10, 10)] * 10

cube_dataset = create_dataset(
    container_dimensions=(10, 10, 10), item_dimensions=cube_items_dimensions
)

items_10_10_10_dataset = create_dataset(
    container_dimensions=(20, 20, 20), item_dimensions=items_10_10_10_dimensions
)


boxes_22_diff = [
    (3, 4, 2),
    (2, 2, 3),
    (2, 2, 2),
    (1, 2, 3),
    (3, 4, 2),
    (3, 4, 3),
    (3, 4, 2),
    (3, 4, 3),
    (3, 4, 2),
    (3, 4, 3),
    (3, 4, 2),
    (3, 4, 2),
    (2, 2, 3),
    (2, 2, 2),
    (1, 2, 3),
    (3, 4, 2),
    (3, 4, 3),
    (3, 4, 2),
    (3, 4, 3),
    (3, 4, 2),
    (3, 4, 3),
    (3, 4, 2),
]  # (width, height, depth)

boxes_8_cubes = [
    (10, 10, 10),
    (10, 10, 10),
    (10, 10, 10),
    (10, 10, 10),
    (10, 10, 10),
    (10, 10, 10),
    (10, 10, 10),
    (10, 10, 10),
]

boxes_15_diff = [
    (12, 6, 4),
    (10, 7, 5),
    (8, 8, 4),
    (10, 5, 3),
    (6, 6, 6),
    (6, 6, 6),
    (8, 5, 4),
    (8, 4, 5),
    (5, 5, 5),
    (7, 5, 3),
    (6, 6, 3),
    (7, 4, 3),
    (5, 5, 5),
    (5, 5, 5),
    (6, 6, 4),
]

boxes_rotate_diff = [
    (10, 1, 1),
    (10, 1, 1),
    (10, 1, 1),
    (10, 1, 1),
    (10, 1, 1),
    (10, 1, 1),
    (10, 1, 1),
    (10, 1, 1),
    (10, 1, 1),
    (10, 1, 1),
]

fill_evrthing_items = [
    (10, 1, 1),
    (10, 1, 1),
    (10, 1, 1),
    (10, 1, 1),
    (10, 1, 1),
    (10, 1, 1),
    (10, 1, 1),
    (10, 1, 1),
    (10, 1, 1),
    (10, 1, 1),
    (10, 1, 1),
]

C_20_20_20__B_15_ALL_FITS = create_dataset(
    container_dimensions=(20, 20, 10), item_dimensions=boxes_15_diff
)

C_20_20_10__B_15_ALL_FITS = create_dataset(
    container_dimensions=(20, 20, 10), item_dimensions=boxes_15_diff
)

test_datasets = create_dataset(
    container_dimensions=(20, 20, 20), item_dimensions=boxes_8_cubes
)

test_dataset2 = create_dataset(
    container_dimensions=(30, 10, 30), item_dimensions=boxes_15_diff
)

MUST_ROTATE_DATASET = create_dataset(
    container_dimensions=(10, 10, 1), item_dimensions=boxes_rotate_diff
)


GIGA_DATASET = create_dataset(
    container_dimensions=(10, 10, 1), item_dimensions=fill_evrthing_items
)


from input import inputdata

input_con = inputdata['V'][0]
input_items = inputdata['v']

input_dataset = create_dataset(
    container_dimensions=input_con, item_dimensions=input_items
)

