class Solution:
    def strongPasswordChecker(self, password: str) -> int:
        n = len(password)
        missing = 3
        if any(c.islower() for c in password):
            missing -= 1
        if any(c.isupper() for c in password):
            missing -= 1
        if any(c.isdigit() for c in password):
            missing -= 1
        runs = []
        i = 0
        while i < n:
            j = i
            while j < n and password[j] == password[i]:
                j += 1

            runs.append(j - i)
            i = j

        if n < 6:
            return max(missing, 6 - n)

        replace = sum(length // 3 for length in runs)
        if n <= 20:
            return max(missing, replace)
        delete = n - 20
        remain_delete = delete
        counts = [0, 0, 0]

        for length in runs:
            if length >= 3:
                counts[length % 3] += 1
        use = min(counts[0], remain_delete)
        replace -= use
        remain_delete -= use
        use = min(counts[1] * 2, remain_delete)
        replace -= use // 2
        remain_delete -= use
        replace -= remain_delete // 3

        return delete + max(missing, replace)
        