class Solution:
    def change(self, amount: int, coins: List[int]) -> int:

        dp = [0] * (amount+1)
        dp[0] = 1

        for coin in coins:
            for a in range(coin,amount+1):
                if amount - coin >= 0:
                    dp[a] = dp[a] + dp[a-coin]
        return dp[amount]