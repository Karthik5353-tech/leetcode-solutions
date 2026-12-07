class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        count = 0
        n = len(hamsters)
        bucket = [False] * n

        for i in range(n):
            if hamsters[i] == 'H':
                if i > 0 and bucket[i-1]:
                    continue
                elif i + 1 < n and hamsters[i+1] == '.':
                    bucket[i+1] = True
                    count += 1
                elif i > 0 and hamsters[i-1] == '.':
                    bucket[i-1] = True
                    count += 1
                else:
                    return -1

        return count