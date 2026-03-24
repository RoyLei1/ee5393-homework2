# Fibonacci Reaction Simulation

This project simulates a molecular reaction network for the Fibonacci procedure over exactly 12 reaction steps.

## Reactions

For each step i = 0, 1, ..., 11:

- Xi -> Y(i+1)
- Yi -> X(i+1) + Y(i+1)

## Run

You can easily run the simulations using the provided Makefile:

```bash
# Run both test cases (0,1 and 3,7) automatically
make all

# Or run them individually:
make test01
make test37
