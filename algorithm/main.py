from Resolver import generate_random_boxes, Resolver, PlacementProcedure
from Plotter import visualize_packing_save

print("Running main.py")

CONTAINER_DIMENSIONS = (5, 5, 5)
# CONTAINER_DIMENSIONS = (12,10,12)


boxes_fit_all = [(2,3,1)] * 10 # * 8 in fact

# boxes_fit_all = generate_random_boxes(100, CONTAINER_DIMENSIONS, 42)

model = Resolver(CONTAINER_DIMENSIONS, boxes_fit_all)

model.fit(patience=10, verbose=True)


ph = PlacementProcedure(container=CONTAINER_DIMENSIONS, boxes=boxes_fit_all, solution=model.solution)

print(len(ph.boxes))

visualize_packing_save(ph, CONTAINER_DIMENSIONS, identifier="fit_all")
