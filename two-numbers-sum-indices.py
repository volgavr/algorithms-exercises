# Есть список чисел (nums)
# Нужно найти индексы (!) чисел, сумма которых равна target
# Одно решение!

class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        n = len(nums)
        a = sorted([(_, i) for i, _ in enumerate(nums)])
        
        for i in range(n):
            v, vi = a[i]
            for j in range(i+1, n):
                w, wi = a[j]
                if (v + w) == target:
                    return [min(vi, wi), max(vi, wi)]