import sys
from bisect import bisect_right



def subset_sums(weights):
    sums = [0]
    for w in weights:
        sums += [s + w for s in sums]
    return sums

def main():
    
    input = sys.stdin.readline
    
    N, C = map(int, input().split())
    weights = list(map(int, input().split()))

    A = subset_sums(weights[:N // 2])
    B = subset_sums(weights[N // 2:])
    B.sort()
    answer = sum(bisect_right(B, C - a) for a in A)   

    print(answer)


main()
