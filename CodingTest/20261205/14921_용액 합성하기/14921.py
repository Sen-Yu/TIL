import sys

def min_abs(a, b):
    return a if abs(a) < abs(b) else b 
    
def main():
    
    input = sys.stdin.readline
    
    N = int(input().strip())
    A = list(map(int, input().split()))
    
    
    left = 0
    right = N-1
    answer = A[left] + A[right]
    
    while left < right :
        feature = A[left] + A[right]
        answer = min_abs(answer, feature)
        if feature == 0:
            break
        elif feature < 0 :
            left +=1
        else:
            right -= 1
    
    print(answer)

main()
