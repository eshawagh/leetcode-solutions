# Problem: Valid Anagram
# Platform: LeetCode
# Problem Number: 242
# Difficulty: Easy
# Pattern: Sorting (canonical form)
# Approach: Anagrams have the same letters with the same counts, so sorting
#           both strings gives identical results. Early exit if lengths differ.
# Time Complexity: O(n log n)
# Space Complexity: O(n)
# Date: 14 Dec 2026 | Attempts: 2nd try, independent
# TODO: Implement the O(n) frequency-array version

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        return sorted(s) == sorted(t)