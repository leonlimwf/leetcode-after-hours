class Solution:
    def isHappy(self, n: int) -> bool:
        def nextNum(n):
            total = 0
            while n>0:
                digit = n%10
                total += digit**2
                n //= 10
            return total
        slow,fast = n,n
        while True:
            slow = nextNum(slow)
            fast = nextNum(nextNum(fast))
            if fast==1:
                return True
            if slow==fast:
                return False
