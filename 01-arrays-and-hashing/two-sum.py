
# Problem: Two Sum
# Platform: LeetCode
# Problem Number: 1
# Difficulty: Easy
# Approach: Sorting + Two Pointers
# Time Complexity: O(n log n)
# Space Complexity: O(n)

class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:

        # Store numbers with their original indices
        indexed_nums = [(num, i) for i, num in enumerate(nums)]

        # Sort based on numbers
        indexed_nums.sort()

        # Initialize two pointers
        left, right = 0, len(nums) - 1

        while left < right:

            current_sum = indexed_nums[left][0] + indexed_nums[right][0]

            if current_sum == target:
                return [indexed_nums[left][1], indexed_nums[right][1]]

            elif current_sum < target:
                left += 1

            else:
                right -= 1

        return []


# Test locally in VS Code
if __name__ == "__main__":

    solution = Solution()

    nums = [2, 7, 11, 15]
    target = 9

    result = solution.twoSum(nums, target)

    print("Input:", nums)
    print("Target:", target)
    print("Output:", result)
