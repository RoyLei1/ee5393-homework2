# Makefile for Fibonacci Reaction Simulation
.PHONY: all test01 test37

all: test01 test37

test01: 
	@echo "Running test with initial values 0 and 1..."
	python3 fib_reaction.py 0 1
	@echo "----------------------------------------"

test37:
	@echo "Running test with initial values 3 and 7..."
	python3 fib_reaction.py 3 7
	@echo "----------------------------------------"
