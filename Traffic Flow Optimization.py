# 3. Traffic Flow Optimization

### Features

* Simulates traffic queues
* Optimizes traffic light timing
* Finds minimum average waiting time

---

```python
import numpy as np
import matplotlib.pyplot as plt

# ----------------------------
# SIMULATION FUNCTION
# ----------------------------

def simulate_traffic(green_time):
    cars = 100
    queue = 0
    total_wait = 0

    for minute in range(60):

        arrivals = np.random.poisson(5)
        queue += arrivals

        if minute % (green_time + 10) < green_time:
            departures = min(queue, 8)
            queue -= departures

        total_wait += queue

    return total_wait / cars

# ----------------------------
# OPTIMIZATION
# ----------------------------

green_times = range(5, 41)
waiting_times = []

for g in green_times:
    avg_wait = simulate_traffic(g)
    waiting_times.append(avg_wait)

best_index = np.argmin(waiting_times)
best_green = list(green_times)[best_index]

print(f"Optimal Green Time: {best_green} minutes")
print(f"Minimum Avg Waiting Time: {waiting_times[best_index]:.2f}")

# ----------------------------
# PLOT
# ----------------------------

plt.figure(figsize=(10,5))
plt.plot(green_times, waiting_times, marker='o')
plt.xlabel("Green Light Duration")
plt.ylabel("Average Waiting Time")
plt.title("Traffic Flow Optimization")
plt.grid()
plt.show()
```

---

---
