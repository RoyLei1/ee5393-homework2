import sys

def fibonacci_reaction_sim(a, b, steps=12):
    history = []
    x, y = a, b

    # Step 0 is the initial state
    history.append((0, x, y))

    #Perform 12 steps
    for i in range(1, steps + 1):
        x_next = y
        y_next = x + y
        x, y = x_next, y_next
        history.append((i, x, y))

    return history


def print_reactions(steps=12):
    print("Reaction network:")
    for i in range(steps):
        print(f"Reaction step {i+1}:")
        print(f"  X{i} -> Y{i+1}")
        print(f"  Y{i} -> X{i+1} + Y{i+1}")
    print()


def print_simulation(a, b, steps=12):
    history = fibonacci_reaction_sim(a, b, steps)

    print(f"Initial input at Step 0: ({a}, {b})")
    print("Simulation result:")
    for step, x, y in history:
        print(f"  Step {step}: ({x}, {y})")

    final_x = history[-1][1]
    final_y = history[-1][2]

    print(f"\nFinal pair after {steps} reaction steps: ({final_x}, {final_y})")
    print(f"Output value(first component): {final_x}")
    print("-" * 40)


if __name__ == "__main__":
    print_reactions(12)

    if len(sys.argv) == 3:
        a = int(sys.argv[1])
        b = int(sys.argv[2])
        print_simulation(a, b, 12)
    else:
        print("Usage: python3 fib_reaction.py <a> <b>")
        print("Example: python3 fib_reaction.py 0 1")
