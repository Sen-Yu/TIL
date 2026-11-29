"""
가장 작은 두 카드 뭉치 합
새 값 삽입정렬
"""
import sys
import heapq
def main():
    input = sys.stdin.readline
    
    N = int(input().strip())
    min_cards = list()
    for idx in range(N):
        cards = int(input().strip())
        heapq.heappush(min_cards, cards)

    answer = 0
    while len(min_cards) > 1:
        now = heapq.heappop(min_cards) + heapq.heappop(min_cards)
        answer += now
        heapq.heappush(min_cards, now)

    print(answer)
main()
