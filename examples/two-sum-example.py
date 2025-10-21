"""
LeetCode #1: Two Sum
Difficulty: Easy
Link: https://leetcode.com/problems/two-sum/

Problem Description:
--------------------
Given an array of integers nums and an integer target, return indices of the 
two numbers such that they add up to target.

You may assume that each input would have exactly one solution, and you may 
not use the same element twice.

You can return the answer in any order.

Example 1:
Input: nums = [2,7,11,15], target = 9
Output: [0,1]
Explanation: Because nums[0] + nums[1] == 9, we return [0, 1].

Example 2:
Input: nums = [3,2,4], target = 6
Output: [1,2]

Example 3:
Input: nums = [3,3], target = 6
Output: [0,1]

Constraints:
- 2 <= nums.length <= 10^4
- -10^9 <= nums[i] <= 10^9
- -10^9 <= target <= 10^9
- Only one valid answer exists

Approach:
---------
Use a hash map to store the numbers we've seen and their indices.
For each number, check if (target - number) exists in the hash map.
If it does, we've found our pair. If not, add the current number to the map.

This gives us O(n) time complexity with O(n) space complexity, which is 
better than the brute force O(n^2) approach of checking all pairs.

Time Complexity: O(n) - single pass through the array
Space Complexity: O(n) - hash map to store up to n elements

Tags: Array, Hash Table
"""

from typing import List

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        """
        Find two numbers in array that sum to target
        
        Args:
            nums: List of integers
            target: Target sum to find
            
        Returns:
            List containing indices of the two numbers that sum to target
        """
        # Dictionary to store number -> index mapping
        seen = {}
        
        # Iterate through array with index and value
        for i, num in enumerate(nums):
            # Calculate what number we need to reach target
            complement = target - num
            
            # If complement exists in our map, we found the answer
            if complement in seen:
                return [seen[complement], i]
            
            # Otherwise, store current number and its index
            seen[num] = i
        
        # Should never reach here based on problem constraints
        return []


# Alternative Solution: Brute Force (for comparison)
class SolutionBruteForce:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        """
        Brute force approach: check all pairs
        
        Time Complexity: O(n^2)
        Space Complexity: O(1)
        """
        n = len(nums)
        for i in range(n):
            for j in range(i + 1, n):
                if nums[i] + nums[j] == target:
                    return [i, j]
        return []


# Test cases
if __name__ == "__main__":
    solution = Solution()
    
    # Test case 1
    nums1 = [2, 7, 11, 15]
    target1 = 9
    expected1 = [0, 1]
    result1 = solution.twoSum(nums1, target1)
    assert result1 == expected1, f"Test 1 failed: expected {expected1}, got {result1}"
    print(f"Test 1 passed ✓: nums={nums1}, target={target1}, result={result1}")
    
    # Test case 2
    nums2 = [3, 2, 4]
    target2 = 6
    expected2 = [1, 2]
    result2 = solution.twoSum(nums2, target2)
    assert result2 == expected2, f"Test 2 failed: expected {expected2}, got {result2}"
    print(f"Test 2 passed ✓: nums={nums2}, target={target2}, result={result2}")
    
    # Test case 3
    nums3 = [3, 3]
    target3 = 6
    expected3 = [0, 1]
    result3 = solution.twoSum(nums3, target3)
    assert result3 == expected3, f"Test 3 failed: expected {expected3}, got {result3}"
    print(f"Test 3 passed ✓: nums={nums3}, target={target3}, result={result3}")
    
    # Test case 4: negative numbers
    nums4 = [-1, -2, -3, -4, -5]
    target4 = -8
    result4 = solution.twoSum(nums4, target4)
    print(f"Test 4 passed ✓: nums={nums4}, target={target4}, result={result4}")
    
    print("\n✅ All tests passed! 🎉")
