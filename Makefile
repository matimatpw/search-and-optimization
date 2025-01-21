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


run-docker-notebook:
	docker compose -f docker-compose-notebook.yml up --build

run-docker-main:
	docker compose -f docker-compose-main.yml up --build