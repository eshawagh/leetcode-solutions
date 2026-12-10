# Problem: Contains Duplicate
# Difficulty: Easy
# Pattern: Hash Set
# Approach: use set to track numbers that are already visited; if numeber is presnt in set return true . otherwise return false
# Time Complexity: O(n)
# Space Complexity: O(n)

class Solution:
    def containsDuplicate(self, nums):
        seen = set()

        for num in nums:
            if num in seen:
                return True

            seen.add(num)

        return False
