"""You are given an integer array nums of length n.

Construct an array prefixGcd where for each index i:

    Let mxi = max(nums[0], nums[1], ..., nums[i]).
    prefixGcd[i] = gcd(nums[i], mxi).

After constructing prefixGcd:

    Sort prefixGcd in non-decreasing order.
    Form pairs by taking the smallest unpaired element and the largest unpaired element.
    Repeat this process until no more pairs can be formed.
    For each formed pair, compute the gcd of the two elements.
    If n is odd, the middle element in the prefixGcd array remains unpaired and should be ignored.

Return an integer denoting the sum of the GCD values of all formed pairs.
The term gcd(a, b) denotes the greatest common divisor of a and b. """
class Solution:
    def gcdSum(self, nums: list[int]) -> int:
        from math import gcd
        max_e = nums[0]
        prefix_gcd = [nums[0]]
        for i in range(1,len(nums)):
            if nums[i]>max_e:
                max_e = nums[i]
            prefix_gcd.append(gcd(max_e,nums[i]))
        prefix_gcd.sort()
        print(prefix_gcd)
        left = 0
        right = len(prefix_gcd)-1
        ans = []
        while (left<right):
            if left==right:
                break
            ans.append(gcd(prefix_gcd[left],prefix_gcd[right]))
            left+=1
            right-=1
        print(ans)
        return sum(ans)

print(Solution().gcdSum([3,6,2,8]))