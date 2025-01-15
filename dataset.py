
class Dataset:
    def __init__(self, container_width, container_height, container_depth, items):
        self.container_width = container_width
        self.container_height = container_height
        self.container_depth = container_depth
        self.items = items

small_items = [
    (3, 4, 2), (2, 2, 3), (2, 2, 2), (1, 2, 3)
]

small_dataset = Dataset(
    container_width=20,
    container_height=10,
    container_depth=4,
    items=small_items
)

medium_items = [
    (3, 4, 2), (2, 2, 3), (2, 2, 2), (1, 2, 3),
    (5, 5, 3), (6, 4, 3), (4, 3, 2), (3, 2, 4),
    (3, 4, 3), (6, 5, 2)
]

medium_dataset = Dataset(
    container_width=20,
    container_height=10,
    container_depth=4,
    items=medium_items
)

full_container_items = [
    (10, 10, 2), (10, 10, 2), (10, 5, 2), (10, 5, 2),
    (5, 5, 4), (5, 5, 4), (5, 5, 4), (5, 5, 4),
    (5, 5, 2), (5, 5, 2), (5, 5, 2), (5, 5, 2),
    (5, 5, 2), (5, 5, 2)
]

cube = [(10,10,1)] * 10
print(cube)

full_container_dataset = Dataset(
    container_width=10,
    container_height=10,
    container_depth=10,
    items=cube
)
