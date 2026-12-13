import sys

def main():
    
    input = sys.stdin.readline
    
    N,S = map(int, input().split())
    numbers = list(map(int, input().split()))
    answer  = 0
    
    sums = [0]
    
    for number in numbers:
        nows = list()
        for s in sums:
            now = s + number
            
            nows.append(now)
            if now == S:
                answer +=1
        sums += nows
        
    print(answer)
main()
