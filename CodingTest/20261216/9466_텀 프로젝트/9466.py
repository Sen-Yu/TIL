"""
학생마다 1명만 지목 -> 단방향 도로, 따라가면 꼬리 -> 순환 모양
순환에 속한 학생만 팀, 꼬리 학생은 팀 X
학생 최대 10만 -> 학생마다 따로 따라가면 O(N^2) 시간초과, 한번 본 학생은 다시 안봄

1. 아직 안 본 학생에서 출발해서 지목한 학생 따라가기, 접근한 순서 기록
2. 이미 본 학생 만나면 멈춤
    - 이번 순회에서 만난 학생 -> 거기서부터 순환, 그 앞은 꼬리
    - 예전 순회에서 만난 학생 -> 이번 경로 전부 꼬리
3. 정답 = 전체 학생 - 순환 학생

재귀 깊이 10만 -> 재귀 대신 while
"""
import sys

def main():

    input = sys.stdin.readline

    T = int(input().strip())

    for _ in range(T):
        n = int(input().strip())
        choice = [0] + list(map(int, input().split()))

        ## 0: 아직 안봄, 그외: 방문한 순회의 출발 학생 번호
        visited = [0] * (n + 1)
        team = 0

        for start in range(1, n + 1):
            ## 이미 결론 난 학생
            if visited[start]:
                continue

            ## 1. 지목 따라가면서 접근 순서 기록
            path = []
            now = start
            while not visited[now]:
                visited[now] = start
                path.append(now)
                now = choice[now]

            ## 2. 이번 순회에서 만난 학생 -> 거기서부터 순환
            if visited[now] == start:
                team += len(path) - path.index(now)
            ## 예전 순회에서 만난 학생 -> 전부 꼬리

        ## 3. 팀 못 만든 학생
        answer = n - team
        print(answer)

main()
