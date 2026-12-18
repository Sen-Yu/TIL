"""
메모리는 M보다 크면서 C의 합은 가장 작은 경우 리턴
DP

M보다 낮은경우 M증가해서 dist에 넣기, M보다 커지면서 거기서부터 넣지않기
"""
import sys

def main():
    input = sys.stdin.readline

    ## params init
    N, M = map(int, input().split())
    A = list(map(int, input().split()))
    m = list(map(int, input().split()))

    ## dist[sum(c)] = sum(A)
    dist = dict()
    dist[0] = 0
    answer = float("INF")

    for n in range(N):
        for c, a in list(dist.items()):
            if a < M :
                if m[n]+c in dist:
                    dist[m[n]+c] = max(dist[m[n]+c], A[n]+a)
                else:
                    dist[m[n]+c] = A[n]+a
                if A[n]+a >= M:
                    answer = min(answer, m[n]+c)

    print(answer)

main()
