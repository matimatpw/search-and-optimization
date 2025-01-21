.PHONY: activate run format build build-main build-notebook run-notebook basic_test perfect_fit_cube not_all_fit_cube \
        perfect_fit all_boxes_fit tetris_container more_boxes run_all clean

# Builds both the main and notebook containers
build: 
	docker compose -f docker-compose-main.yml up --build
	docker compose -f docker-compose-notebook.yml up --build

build-main: 
	docker compose -f docker-compose-main.yml build

build-notebook:
	docker compose -f docker-compose-notebook.yml build

# Run Jupyter Notebook
run-notebook:
	docker compose -f docker-compose-notebook.yml up --build



# Run basic_test
basic_test:
    docker-compose -f docker-compose-main.yml up basic_test

# Run perfect_fit_cube
perfect_fit_cube:
    docker-compose -f docker-compose-main.yml up perfect_fit_cube

not_all_fit_cube:
	docker-compose -f docker-compose-main.yml up not_all_fit_cube

# Run the perfect_fit test
perfect_fit:
    docker-compose -f docker-compose-main.yml up perfect_fit

# Run the all_boxes_fit test
all_boxes_fit:
    docker-compose -f docker-compose-main.yml up all_boxes_fit

# Run the tetris_container test
tetris_container:
    docker-compose -f docker-compose-main.yml up tetris_container

# Run the more_boxes test
more_boxes:
    docker-compose -f docker-compose-main.yml up more_boxes

# Run all tests from main.py
run_all:
	docker-compose -f docker-compose-main.yml up 

# Format code with black
make format:
	@echo "Formatting the code"
	@black .
