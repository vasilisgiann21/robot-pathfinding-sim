# Grid Robot Pathfinding Simulator

A Python simulation of an autonomous agent navigating a grid environment. The project contrasts "blind" systemic movement with intelligent, graph-search pathfinding to achieve goals efficiently.

## 🛠 Technical Highlights
* **Search Algorithms (AI):** Implements **Breadth-First Search (BFS)** to guarantee the shortest path to the nearest target item, avoiding obstacles dynamically.
* **State-Space Navigation:** Handles 2D array matrix coordinate mathematics to track neighbors, boundaries, and collision detection.
* **Algorithm Comparison:** Evaluates the efficiency (steps taken) of an intelligent heuristic (BFS) against a brute-force sweep algorithm.
* **Data Structures:** Heavily leverages sets for $O(1)$ visited-node lookups and `collections.deque` for the BFS queue to ensure optimal performance.

## 🚀 Usage

Ensure you have a `world.txt` file in the directory mapping the grid (using `.` for empty space, `#` for obstacles, and `*` for items).

```bash
python robot_mid.py
```
The simulation will automatically run both strategies and log the robot's movement, score, and efficiency.
