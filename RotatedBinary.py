def findMin(nums):
    left, right = 0, len(nums) - 1
    
    while left < right:
        mid = left + (right - left) // 2
        
        if nums[mid] > nums[right]:
            left = mid + 1
        else:
            right = mid
    
    return nums[left]

# Testing
nums1 = [3, 4, 5, 1, 2]
nums2 = [4, 5, 6, 7, 0, 1, 2]
nums3 = [11, 13, 15, 17]

print("Minimum:", findMin(nums1))  # Output: 1
print("Minimum:", findMin(nums2))  # Output: 0
print("Minimum:", findMin(nums3))  # Output: 11
