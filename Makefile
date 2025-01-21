.PHONY: run

run:
	@echo "Running the program"
	@python3 algorithm/main.py

build-docker-notebook:
	docker build -t 3d-bp-notebook .

run-docker-notebook:
	docker run -p 8888:8888 3d-bp-notebook