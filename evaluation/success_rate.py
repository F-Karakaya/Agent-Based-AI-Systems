"""
Success Rate Evaluation.

This script runs a simulated evaluation of Agent success rates across diverse tasks.
It generates a plot visualizing the success rate.
"""

import sys
import os
import random
import json

try:
    import matplotlib.pyplot as plt
except ImportError:
    plt = None

# Adjust path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

def main():
    print("--- Running Success Rate Evaluation ---")
    
    # Simulation Parameters
    num_runs = 50
    difficulties = ["Easy", "Medium", "Hard"]
    
    results = {diff: {"success": 0, "total": 0} for diff in difficulties}
    
    # Run Simulation
    for i in range(num_runs):
        difficulty = random.choice(difficulties)
        results[difficulty]["total"] += 1
        
        # Simulate probability of success based on difficulty
        prob = 0.95 if difficulty == "Easy" else 0.75 if difficulty == "Medium" else 0.45
        
        if random.random() < prob:
            results[difficulty]["success"] += 1
            
    # Calculate Rates
    categories = []
    rates = []
    
    print("\nResults:")
    for diff in difficulties:
        total = results[diff]["total"]
        if total > 0:
            rate = (results[diff]["success"] / total) * 100
        else:
            rate = 0
        categories.append(diff)
        rates.append(rate)
        print(f"Difficulty: {diff}, Runs: {total}, Success Rate: {rate:.2f}%")
        
    # Generate Plot
    output_dir = "outputs/plots"
    os.makedirs(output_dir, exist_ok=True)
    
    if plt:
        plt.figure(figsize=(8, 6))
        plt.bar(categories, rates, color=['green', 'orange', 'red'])
        plt.title('Agent Success Rate by Task Difficulty')
        plt.xlabel('Difficulty')
        plt.ylabel('Success Rate (%)')
        plt.ylim(0, 100)
        
        for i, v in enumerate(rates):
            plt.text(i, v + 1, f"{v:.1f}%", ha='center')
            
        plot_path = os.path.join(output_dir, "success_rate.png")
        plt.savefig(plot_path)
        print(f"\nPlot saved to {plot_path}")
    else:
        print("\nWarning: 'matplotlib' not installed. Skipping plot generation.")
        # Fallback: create a dummy image or text
        with open(os.path.join(output_dir, "success_rate_no_plot.txt"), "w") as f:
            f.write("Matplotlib missing. See console output for data.")

if __name__ == "__main__":
    main()
