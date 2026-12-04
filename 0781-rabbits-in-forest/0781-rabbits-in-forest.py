from collections import Counter

class Solution:
    def numRabbits(self, answers):
        count = Counter(answers)
        total = 0

        for x, freq in count.items():
            group_size = x + 1

            total += ((freq + group_size - 1) // group_size) * group_size

        return total
        