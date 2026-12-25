"""Synthetic scoring latency demo (no external services)."""
import time, statistics, random
random.seed(7)
def score(amount, velocity, geo_km):
    return min(0.99, 0.05 + amount/20000 + velocity*0.08 + geo_km/5000)
lat=[]
for _ in range(1000):
    t=time.perf_counter(); score(random.uniform(5,2000), random.randint(0,5), random.uniform(0,800)); lat.append((time.perf_counter()-t)*1000)
lat.sort(); print(f"scored=1000 p50_ms={lat[500]:.3f} p95_ms={lat[950]:.3f} p99_ms={lat[990]:.3f}")
print("example risk:", round(score(1800,4,650),3))
