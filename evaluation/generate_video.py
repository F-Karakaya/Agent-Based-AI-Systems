"""
Generate Video Demo.

This script generates a simple animated GIF to visualize agent execution or success rate changes
over time. It uses Matplotlib's animation module.
"""

import sys
import os
import random
import math

try:
    import matplotlib.pyplot as plt
    import matplotlib.animation as animation
    import numpy as np
except ImportError:
    plt = None
    np = None

# Adjust path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

def main():
    print("--- Generating Animated Demo ---")
    output_dir = "outputs/videos"
    os.makedirs(output_dir, exist_ok=True)
    
    if not plt or not np:
        print("Matplotlib or Numpy missing. Cannot generate animation.")
        return

    # Data: Simulate Agent "Confidence" doing a task over 50 steps
    steps = np.arange(50)
    confidence = [min(0.99, 0.1 + 0.02*i + 0.05*math.sin(i/5)) for i in steps]
    
    fig, ax = plt.subplots(figsize=(6, 4))
    line, = ax.plot([], [], lw=2, color='blue')
    
    ax.set_xlim(0, 50)
    ax.set_ylim(0, 1.1)
    ax.set_xlabel('Steps')
    ax.set_ylabel('Agent Confidence')
    ax.set_title('Agent Execution Confidence Over Time')
    ax.grid(True)
    
    def init():
        line.set_data([], [])
        return line,
    
    def update(frame):
        x = steps[:frame]
        y = confidence[:frame]
        line.set_data(x, y)
        return line,
    
    ani = animation.FuncAnimation(fig, update, frames=len(steps), init_func=init, blit=True)
    
    # Save as GIF
    # Note: Requires 'pillow' or 'imagemagick'. Matplotlib usually defaults to Pillow for gifs.
    try:
        save_path = os.path.join(output_dir, "agent_confidence.gif")
        ani.save(save_path, writer='pillow', fps=10)
        print(f"Animation saved to {save_path}")
    except Exception as e:
        print(f"Could not save GIF (missing pillow?): {e}")

if __name__ == "__main__":
    main()
