# Problem: Top K Frequent Elements
# Platform: LeetCode
# Problem Number: 347
# Difficulty: Medium
# Pattern: Hash Map frequency count + Sort / Bucket
# Approach: Count each number with a dict, sort the numbers by count
#           (highest first), and take the first k.
# Time Complexity: O(n log n)
# Space Complexity: O(n)
# Date: 16 Dec 2026 | Attempts: needed solution, retype from memory
# TODO: Re-solve independently, then try the bucket version

class Solution:
    def topKFrequent(self, nums, k):
        count = {}                          # number -> how many times it appears

        for num in nums:
            if num in count:
                count[num] += 1
            else:
                count[num] = 1

        sorted_nums = sorted(count, key=count.get, reverse=True)

        return sorted_nums[:k]


# Follow-up approach: bucket sort
# Idea: frequency can't exceed n, so buckets[i] holds numbers that appear i times.
# Time Complexity: O(n) | Space Complexity: O(n)

class SolutionBuckets:
    def topKFrequent(self, nums, k):
        count = {}
        for num in nums:
            if num in count:
                count[num] += 1
            else:
                count[num] = 1

        buckets = []
        for i in range(len(nums) + 1):
            buckets.append([])

        for num in count:
            freq = count[num]
            buckets[freq].append(num)

        result = []
        for i in range(len(buckets) - 1, 0, -1):    # highest frequency first
            for num in buckets[i]:
                result.append(num)
                if len(result) == k:
                    return result