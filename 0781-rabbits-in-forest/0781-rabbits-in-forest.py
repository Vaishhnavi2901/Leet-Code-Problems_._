from collections import Counter
import math

class Solution:
    def numRabbits(self, answers):
        count = Counter(answers)
        result = 0

        for x, freq in count.items():
            group_size = x + 1
            groups = math.ceil(freq / group_size)
            result += groups * group_size

        return result
        