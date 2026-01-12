"""
Latency Analysis Evaluation.

This script analyzes the correlation between the number of steps in a plan
and the total execution latency.
"""

import sys
import os
import random
import time

try:
    import matplotlib.pyplot as plt
except ImportError:
    plt = None

# Adjust path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

def main():
    print("--- Running Latency Analysis ---")
    
    # Simulate Data
    # Assumption: More steps = higher latency, plus some variance
    data_points = 30
    steps_list = []
    latency_list = []
    
    for _ in range(data_points):
        steps = random.randint(1, 10)
        # Base latency 0.5s per step + random noise
        latency = (steps * 0.5) + random.uniform(0.1, 1.0)
        
        steps_list.append(steps)
        latency_list.append(latency)
        
    print(f"Generated {data_points} data points.")
    
    # Analysis
    avg_latency_per_step = sum(latency_list) / sum(steps_list)
    print(f"Average Latency per Step: {avg_latency_per_step:.4f} seconds")
    
    # Generate Plot
    output_dir = "outputs/plots"
    os.makedirs(output_dir, exist_ok=True)
    
    if plt:
        plt.figure(figsize=(8, 6))
        plt.scatter(steps_list, latency_list, alpha=0.7)
        plt.title('Execution Latency vs. Step Count')
        plt.xlabel('Number of Steps')
        plt.ylabel('Total Latency (s)')
        plt.grid(True)
        
        plot_path = os.path.join(output_dir, "latency_analysis.png")
        plt.savefig(plot_path)
        print(f"\nPlot saved to {plot_path}")
    else:
        print("\nWarning: 'matplotlib' not installed. Skipping plot generation.")

if __name__ == "__main__":
    main()
