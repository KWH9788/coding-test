def solution(board, h, w):
    # 인접한 같은 색깔 개수 변수
    n = 0
    
    # 가로, 세로 길이 변수
    w_l = len(board[0])
    h_l = len(board)
    
    # 오른쪽, 위, 아래, 왼쪽 변화량을 저장
    dh = [0, 1, -1, 0]
    dw = [1, 0, 0, -1]
    
    # 지정한 칸의 색깔 변수
    c = board[h][w]
    
    # 오른쪽, 위, 아래, 왼쪽 탐색
    for i in range(4):
        d1, d2 = dh[i], dw[i]
        if 0 > h + d1 or h + d1 >= h_l or 0 > w + d2 or w + d2 >= w_l:
            continue
            
        if c == board[h + d1][w + d2]:
            n += 1
    
    return n