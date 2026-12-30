from collections import defaultdict

def solution(data, ext, val_ext, sort_by):
    answer = []
    
    # 기준 컬럼 인덱싱
    ext_dict = defaultdict(int)
    for i, e in enumerate(["code", "date", "maximum", "remain"]):
        ext_dict[e] = i
    
    # 타겟 컬럼 인덱스 저장
    index = ext_dict[ext]
    for d in data:
        # val_ext보다 작은 데이터만 뽑기
        if d[index] < val_ext:
            answer.append(d)
    
    # 지정한 컬럼을 기준으로 오름차순 정렬
    answer.sort(key=lambda x: x[ext_dict[sort_by]])
    
    return answer