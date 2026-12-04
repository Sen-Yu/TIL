import sys
from bisect import bisect_left
def main():
    
    input = sys.stdin.readline
    
    N = int(input().strip())
    cards = list(map(int, input().split()))
    cards.sort()
    M = int(input().strip())
    numbers = list(map(int, input().split()))
    answers = list()
    for number in numbers:
        answer = 0
        left = bisect_left(cards, number)
        if left < N and cards[left] == number:
            answer = 1
        
        answers.append(answer)
    
    print(*answers)

main()
