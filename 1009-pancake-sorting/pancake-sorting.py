class Solution(object):
    def pancakeSort(self, arr):
        """
        :type arr: List[int]
        :rtype: List[int]
        """
        n = len(arr)
        if n <= 1:
            return []

        tower = arr[:]
        log = []

        def flip(k):
            if k <= 1:
                return
            tower[:k] = tower[:k][::-1]
            log.append(k)

        def sort_top(m):
            for size in range(m, 1, -1):
                idx = tower.index(max(tower[:size]), 0, size)
                if idx == size - 1:
                    continue
                flip(idx + 1)
                flip(size)

        mid = n // 2
        sort_top(mid)
        flip(n)
        sort_top(n - mid)

        for pos in range(n - 1, 0, -1):
            target = n - pos
            if tower[pos] != target:
                flip(pos + 1)

        flip(n)
        return log
