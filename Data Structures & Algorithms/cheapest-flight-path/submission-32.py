class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        prices = [float("inf")] * n
        prices[src] = 0

        for _ in range(k + 1):
            next_prices = prices.copy()
            
            for u, v, fare in flights:
                next_prices[v] = min(next_prices[v], prices[u] + fare)
            prices = next_prices
            
        return prices[dst] if prices[dst] != float("inf") else -1
                