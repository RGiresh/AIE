"""
The idea: count the "K/V computations" to generate N tokens, two ways:
- Naive (no cache): at step i, recompute K/V for all i tokens generated so far -> 1+1+...+N
- With cache: at each step, compute only the 1 new token's K/V -> 1+1+...+1 = N
"""
def naive_cost(N: int) -> int:
    """Compute the naive cost of generating N tokens."""
    total_cost = 0
    for i in range(1, N + 1):
        total_cost += i
    return total_cost

def cached_cost(N: int) -> int:
    """Compute the cached cost of generating N tokens."""
    total_cost = 0
    for i in range(1, N + 1):
        total_cost += 1
    return total_cost

for N in [10, 100, 1000]:
    naive = naive_cost(N)
    cached = cached_cost(N)
    print(f"N = {N}: Naive cost = {naive}, Cached cost = {cached}, Speedup = {round(naive / cached, 1)}")