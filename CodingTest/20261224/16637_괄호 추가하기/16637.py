"""

3 8 7 9 2
+ * - *

3 8
+
min = [3,11]
max = [3,11]

3 8 7
+*
min = [3,11] -> [3,11,59]
max = [3,11]  -> [3,11,77]

"""
import sys

def calculate(a,operate,b):
    if operate == "+":
        return a+b
    elif operate == "-":
        return a-b
    else:
        return a*b

def main():
    input = sys.stdin.readline

    ## params init
    N = int(input().strip())
    line = input().strip()
    nums = list(map(int, line[::2]))
    n = len(nums)
    ops = line[1::2]
    max_dp = [float("-inf")] * n
    min_dp = [float("inf")] * n
    max_dp[0] = nums[0]
    min_dp[0] = nums[0]
    for idx in range(len(ops)):
        if idx >=1:
            now = calculate(nums[idx],ops[idx],nums[idx+1])
            dp = [calculate(max_dp[idx-1],ops[idx-1],now), calculate(max_dp[idx],ops[idx],nums[idx+1]),
             calculate(min_dp[idx-1],ops[idx-1],now), calculate(min_dp[idx],ops[idx],nums[idx+1])]
            max_dp[idx+1] = max(dp)
            min_dp[idx+1] = min(dp)
        else:
            max_dp[idx+1] = calculate(max_dp[idx],ops[idx],nums[idx+1])
            min_dp[idx+1] = calculate(min_dp[idx],ops[idx],nums[idx+1])
    print(max_dp[len(ops)])

main()
