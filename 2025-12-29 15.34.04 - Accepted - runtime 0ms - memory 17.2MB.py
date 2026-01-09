class Solution:
    def countOperations(self, num1: int, num2: int) -> int:
        # Similar to GCD algorithm - count steps
        # Time: O(log(min(a,b))), Space: O(1)
        ops = 0
        while num1 > 0 and num2 > 0:
            if num1 >= num2:
                ops += num1 // num2
                num1 = num1 % num2
            else:
                ops += num2 // num1
                num2 = num2 % num1
        return ops