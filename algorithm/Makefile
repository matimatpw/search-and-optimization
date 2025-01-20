.PHONY: activate run

activate:
	@echo "Activating the virtual environment"
	. .venv/bin/activate

run:
	@echo "Running the program"
	@python3 main.py

make format:
	@echo "Formatting the code"
	@black .


build-docker-notebook:
	docker build -t 3d-bp-notebook .

run-docker-notebook:
	docker run -p 8888:8888 3d-bp-notebook