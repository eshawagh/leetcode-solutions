# 49. Group Anagrams
# Pattern: Hash Map with canonical key
# Trick: anagrams share the same sorted letters, so use that as the dict key
# Time: O(n * k log k) | Space: O(n * k)
# Date: 14 Dec 2026 | Attempts: needed (brute force gave TLE, 113/130)

class Solution:
    def groupAnagrams(self, strs):
        boxes = {}                          # label -> list of words

        for word in strs:
            label = "".join(sorted(word))   # "eat" -> "aet"

            if label not in boxes:
                boxes[label] = []

            boxes[label].append(word)

        return list(boxes.values())