"""
역순 돌면서 가장 현재숫자보다 가장 큰숫자에서 멈추기
"""
import sys
def main():
    input = sys.stdin.readline

    ## params init
    N = int(input().strip())
    A = list(map(int, input().split()))
    answer = []

    stack = list()

    for idx in range(N-1, -1,-1):

        while stack:
            if A[idx] >= stack[-1]:
                stack.pop()
            else:
                break
        if stack:
            answer.append(stack[-1])
        else:
            answer.append(-1)
        stack.append(A[idx])
    answer.reverse()
    print(*answer)

main()
