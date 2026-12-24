"""
0 = 0
0 1 = 1
01
(01)

0 1 2 = 2

0(12)
012


"""
import sys
def calculate(a,operate,b):
    if operate == "+":
        return a+b
    elif operate == "-":
        return a-b
    else:
        return a*b

def evaluate(now_nums, now_ops):

    global answer

    for idx in range(len(now_ops)-1, -1, -1):
        if now_ops[idx] == "*":
            now_nums[idx] = calculate(now_nums[idx], "*", now_nums[idx+1])
            now_ops[idx] = ""
        else:
            continue

    result = now_nums[0]

    for idx in range(len(now_ops)):
        if now_ops[idx] == "":
            continue
        result = calculate(result, now_ops[idx], now_nums[idx+1])

    answer = max(answer, result)

def main():
    input = sys.stdin.readline

    ## params init
    N = int(input().strip())
    line = input().strip()
    nums = list(map(int, line[::2]))
    n = len(nums)
    ops = line[1::2]
    global answer
    answer = float("-inf")

    def dfs(i, now_nums, now_ops, duplicate):

        if i == n:
            evaluate(now_nums.copy(), now_ops.copy())

        elif i == 0:
            new_nums = now_nums + [nums[i]]
            dfs(i+1, new_nums, now_ops, False)

        elif i >= 1:
            ## 괄호O
            if not duplicate:
                dfs(i+1, now_nums[:-1] + [calculate(now_nums[-1], ops[i-1] ,nums[i])], now_ops, True)
            ## 괄호X
            new_nums = now_nums + [nums[i]]
            new_ops = now_ops + [ops[i-1]]
            dfs(i+1, new_nums, new_ops, False)

    dfs(0,[],[],False)

    print(answer)

main()
