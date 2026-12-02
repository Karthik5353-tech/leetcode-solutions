class Solution:
    def smallestStringWithSwaps(self, s, pairs):
        n = len(s)
        graph = [[] for _ in range(n)]

        for a, b in pairs:
            graph[a].append(b)
            graph[b].append(a)

        visited = set()
        ans = list(s)

        def dfs(i, indexes, chars):
            visited.add(i)
            indexes.append(i)
            chars.append(s[i])

            for j in graph[i]:
                if j not in visited:
                    dfs(j, indexes, chars)

        for i in range(n):
            if i not in visited:
                indexes = []
                chars = []

                dfs(i, indexes, chars)

                indexes.sort()
                chars.sort()

                for j, ch in zip(indexes, chars):
                    ans[j] = ch

        return ''.join(ans)