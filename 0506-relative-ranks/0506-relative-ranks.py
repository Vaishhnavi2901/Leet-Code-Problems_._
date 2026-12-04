class Solution:
    def findRelativeRanks(self, score: List[int]) -> List[str]:
        n = len(score)
        answer = [""] * n

        ranked = sorted(
            enumerate(score),
            key=lambda x: x[1],
            reverse=True
        )

        for place, (idx, _) in enumerate(ranked, start=1):
            if place == 1:
                answer[idx] = "Gold Medal"
            elif place == 2:
                answer[idx] = "Silver Medal"
            elif place == 3:
                answer[idx] = "Bronze Medal"
            else:
                answer[idx] = str(place)

        return answer

        