from Resolver import generate_random_boxes, Resolver, PlacementProcedure
from Plotter import Plotter, visualize_packing, visualize_packing_save
import time


CONTAINER_DIMENSIONS = (219, 109, 127)
# CONTAINER_DIMENSIONS = (12,10,12)


# boxes_fit_all = [(5,6,6)] * 10 # * 8 in fact

boxes_fit_all = generate_random_boxes(100, CONTAINER_DIMENSIONS, 42)

model = Resolver(CONTAINER_DIMENSIONS, boxes_fit_all)

model.fit(patience=2, verbose=True)


ph = PlacementProcedure(container=CONTAINER_DIMENSIONS, boxes=boxes_fit_all, solution=model.solution)

visualize_packing_save(ph, CONTAINER_DIMENSIONS, identifier="fit_all")

