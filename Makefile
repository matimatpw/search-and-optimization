.PHONY: boxes

# Fix - pass path to venv as argument
activate: 
	@echo "Activating the virtual environment"
	. .venv/bin/activate

run:
	@echo "Running the program"
	@python3 main.py 42
make format:
	@echo "Formatting the code"
	@black .


boxes:
	python main.py boxes $(filter-out $@,$(MAKECMDGOALS))

%:
	@:
