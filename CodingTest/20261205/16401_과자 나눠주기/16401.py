import sys
def main():
    
    input = sys.stdin.readline
    
    M, N = map(int, input().split())
    snacks = list(map(int, input().split()))
    answer = 0
    
    left = 1
    right = max(snacks)
    while left <= right:
        
        mid = (left + right) // 2
        count = 0
        idx = N-1
        while count < M and idx >= 0:
            count += snacks[idx] // mid
            idx-=1
        if count >= M:
            answer = mid
            left = mid+1
        else :
            right = mid-1
    
    print(answer)

main()
