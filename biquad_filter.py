def simulate_biquad_filter():
    """
    Simulate the biquad filter in Figure 2 for 5 RGB cycles.

    Input sequence:
        X = [100, 5, 500, 20, 250]

    State variables:
        B1 = first delay-stage output from the previous cycle
        B2 = second delay-stage output from the previous cycle

    Update equations:
        x_total = x_in + B1/8 + B2/8
        Y       = x_total/8 + B1/8 + B2/8

        next_B2 = B1
        next_B1 = x_total
    """

    # External inputs given in the homework
    external_inputs = [100, 5, 500, 20, 250]

    # Initial delay states
    B1 = 0.0
    B2 = 0.0

    # Store results for later use
    results = []

    print("Starting Biquad Filter Simulation for 5 Cycles...\n")
    print(f"{'Cycle':<8} | {'Input X':<10} | {'Main Signal':<15} | {'Output Y'}")
    print("-" * 60)

    for cycle, x_in in enumerate(external_inputs, start=1):
        # Step 1: compute the total signal at node X / main path
        x_total = x_in + (B1 / 8.0) + (B2 / 8.0)

        # Step 2: compute the output Y
        Y = (x_total / 8.0) + (B1 / 8.0) + (B2 / 8.0)

        # Print current cycle result
        print(f"{cycle:<8} | {x_in:<10.4f} | {x_total:<15.6f} | {Y:.6f}")

        # Save results
        results.append({
            "cycle": cycle,
            "input_x": x_in,
            "main_signal": x_total,
            "output_y": Y,
            "prev_B1": B1,
            "prev_B2": B2
        })

        # Step 3: update delay states for next cycle
        next_B2 = B1
        next_B1 = x_total

        B1 = next_B1
        B2 = next_B2

    return results


def print_summary_table(results):
    print("\nSummary of Outputs:")
    print(f"{'Cycle':<8} | {'X[n]':<10} | {'Y[n]'}")
    print("-" * 32)

    for r in results:
        print(f"{r['cycle']:<8} | {r['input_x']:<10.4f} | {r['output_y']:.6f}")


if __name__ == "__main__":
    results = simulate_biquad_filter()
    print_summary_table(results)
