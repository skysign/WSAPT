from collections import deque, defaultdict


def solution(land):
    answer = 0
    max_r = len(land)
    max_c = len(land[0])
    oil = [[0] * max_c for _ in range(max_r)]
    oil_ouantity = defaultdict(int)
    visited = [[False] * max_c for _ in range(max_r)]

    oil_count = 1

    for r in range(max_r):
        for c in range(max_c):
            if oil[r][c] == 0 and land[r][c] == 1 and visited[r][c] == False:
                oil_mark(land, r, c, max_r, max_c, oil_count, oil, oil_ouantity, visited)
                oil_count += 1

    for c in range(max_c):
        answer_local = 0
        consumed_oil_count = set()

        for r in range(max_r):
            oil_count_local = oil[r][c]
            if oil_count_local != 0 and oil_count_local not in consumed_oil_count:
                answer_local += oil_ouantity[oil_count_local]
                consumed_oil_count.add(oil_count_local)

        answer = max(answer, answer_local)

    return answer

def oil_mark(land, src_r, src_c, max_r, max_c, oil_count, oil, oil_ouantity, visited):
    answer_local = 0
    queue = deque([[src_r, src_c]])

    while queue:
        sr, sc = queue.popleft()
        if land[sr][sc] == 1 and visited[sr][sc] == False:
            answer_local += 1
            oil[sr][sc] = oil_count
            visited[sr][sc] = True

            drc = [[-1, 0], [1, 0], [0, 1], [0, -1]]
            for dr, dc in drc:
                nr, nc = sr + dr, sc + dc
                if 0 <= nr < max_r and 0 <= nc < max_c and visited[nr][nc] == False and land[nr][nc] == 1:
                    queue.append([nr, nc])

    oil_ouantity[oil_count] = answer_local
