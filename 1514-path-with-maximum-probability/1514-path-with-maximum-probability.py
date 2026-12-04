import heapq
from collections import defaultdict

class Solution:
    def maxProbability(self, n, edges, succProb, start, end):
        graph = defaultdict(list)

        for (u, v), prob in zip(edges, succProb):
            graph[u].append((v, prob))
            graph[v].append((u, prob))

        max_prob = [0.0] * n
        max_prob[start] = 1.0

        heap = [(-1.0, start)]

        while heap:
            prob, node = heapq.heappop(heap)
            prob = -prob

            if node == end:
                return prob

            if prob < max_prob[node]:
                continue

            for neighbor, edge_prob in graph[node]:
                new_prob = prob * edge_prob

                if new_prob > max_prob[neighbor]:
                    max_prob[neighbor] = new_prob
                    heapq.heappush(heap, (-new_prob, neighbor))

        return 0.0
        