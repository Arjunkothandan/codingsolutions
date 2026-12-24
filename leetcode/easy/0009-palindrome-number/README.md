# Palindrome Number

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given an integer `x`, return `true` if `x` is a **palindrome**, and `false` otherwise.

 

Original
Python3
 **Example 1:** 

```
Input: x = 121
Output: true
Explanation: 121 reads as 121 from left to right and from right to left.

```

 **Example 2:** 

```
Input: x = -121
Output: false
Explanation: From left to right, it reads -121. From right to left, it becomes 121-. Therefore it is not a palindrome.

```

 **Example 3:** 

```
Input: x = 10
Output: false
Explanation: Reads 01 from right to left. Therefore it is not a palindrome.

```

 

 **Constraints:** 

- `-231 <= x <= 231 - 1`

 

 **Follow up:** Could you solve it without converting the integer to a string?

## Solution

**Language:** Python  
**Runtime:** 22 ms (beats 11.01%)  
**Memory:** 19.4 MB (beats 5.21%)  
**Submitted:** 2026-12-24T16:45:04.336Z  

```py
class Solution:
    def isPalindrome(self, x: int) -> bool:
        n = abs(x)
        temp = n
        rev = 0

        if x < 0:
            return False
        
        while n!=0:
            rev = rev*10 + n%10
            n//=10
        return True if rev == temp else False
```

---

[View on LeetCode](https://leetcode.com/problems/palindrome-number/)