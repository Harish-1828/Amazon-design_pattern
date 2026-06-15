class Solution:
    def tour(self, lis, n):

        start = 0
        balance = 0
        deficit = 0

        for i in range(n):
            balance += lis[i].petrol - lis[i].distance

            if balance < 0:
                deficit += balance
                start = i + 1
                balance = 0

        return start if balance + deficit >= 0 else -1