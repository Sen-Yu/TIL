import sys

def main():
    
    input = sys.stdin.readline
    
    N = int(input().strip())
    numbers = list(map(int, input().split()))
    answer  = 0
    
    sums = [0]
    
    for number in numbers:
        sums += [number+s for s in sums]
    
    sums = set(sums)
    n = 1
    while answer == 0:
        if n not in sums:
            answer = n
        n += 1

        
    print(answer)
main()
