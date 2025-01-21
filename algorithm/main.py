from Resolver import generate_random_boxes, Resolver, PlacementProcedure
from Plotter import visualize_packing_save

print("Running main.py...")

# basic test
def basic_test():
    print("Running basic_test ...")
    container_dimensions = (5, 4, 3)

    boxes = [(2,3,1)] * 10 

    model = Resolver(container_dimensions, boxes)

    model.fit(patience=10, verbose=True)

    ph = PlacementProcedure(container=container_dimensions, boxes=boxes, solution=model.solution)

    print(len(ph.boxes))

    visualize_packing_save(ph, container_dimensions, identifier="basic_test")


# perfect fit cube
def perfect_fit_cube():
    print("Running perfect_fit_cube...")
    container_dimensions = (8,8,8)
    boxes = [(4,4,4)] * 4

    model = Resolver(container_dimensions, boxes)

    model.fit(patience=10, verbose=True)

    ph = PlacementProcedure(container=container_dimensions, boxes=boxes, solution=model.solution)

    visualize_packing_save(ph, container_dimensions, identifier="perfect_fit_cube")

# cube not all fits inside
def not_all_fit_cube():
    print("Running not_all_fit_cube...")
    container_dimensions = (8,8,8)
    boxes = [(4,4,4)] * 10 # 10 boxes but fits just 8

    model = Resolver(container_dimensions, boxes)

    model.fit(patience=10, verbose=True)

    ph = PlacementProcedure(container=container_dimensions, boxes=boxes, solution=model.solution)

    visualize_packing_save(ph, container_dimensions, identifier="not_all_fit_cube")

# Test where boxes fit perfectly inside container
def test_perfect_fit():
    print("Running test_perfect_fit...")
    container_dimensions = (12, 8, 16)
    boxes = [(4, 6, 8)] * 8

    model = Resolver(container_dimensions, boxes)
    model.fit(patience=10, verbose=True)

    ph = PlacementProcedure(container=container_dimensions, boxes=boxes, solution=model.solution)
    visualize_packing_save(ph, container_dimensions, identifier="perfect_fit")


# Test where all boxes fit inside container
def test_all_boxes_fit():
    print("Running test_all_boxes_fit...")
    container_dimensions = (20, 25, 30)
    boxes = [(5, 6, 6)] * 10

    model = Resolver(container_dimensions, boxes)
    model.fit(patience=7, verbose=True)

    ph = PlacementProcedure(container=container_dimensions, boxes=boxes, solution=model.solution)
    visualize_packing_save(ph, container_dimensions, identifier="fit_all")


# Test where not all boxes fit inside big container (Tetris container)
def test_tetris_container():
    print("Running test_tetris_container...")
    container_dimensions = (88, 111, 222)
    boxes = generate_random_boxes(100, container_dimensions, seed=60)

    model = Resolver(container_dimensions, boxes)
    model.fit(patience=10, verbose=True)

    ph = PlacementProcedure(container=container_dimensions, boxes=boxes, solution=model.solution)
    visualize_packing_save(ph, container_dimensions, identifier="tetris_container")


# Test on the same container as above, but with much more boxes (still fits a similar number of boxes inside)
def test_more_boxes():
    print("Running test_more_boxes...")
    container_dimensions = (88, 111, 222)
    boxes = generate_random_boxes(200, container_dimensions, seed=60)  # 200 boxes

    model = Resolver(container_dimensions, boxes)
    model.fit(patience=10, verbose=True)

    ph = PlacementProcedure(container=container_dimensions, boxes=boxes, solution=model.solution)
    visualize_packing_save(ph, container_dimensions, identifier="more_boxes")

