# 병합 정렬 (Merge sort)
# 대표적인 분할 정복(Divide and Conquer) 기반의 정렬 알고리즘 입니다. 
# 핵심 동작 방식 
# 1. 분할 (Divide)
# 	• 정렬할 전체 배열을 크기가 거의 같은 2개의 부분 배열로 나눕니다.
# 	• 이 과정을 재귀적으로 반복하여, 최종적으로 배열의 크기가 1이 될 때까지 쪼갭니다. (크기가 1인 배열은 이미 자체로 정렬된 상태로 봅니다.)
# 2. 정복 (Conquer)
# 	• 부분 배열을 정렬합니다. 크기가 1인 상태까지 쪼갰기 때문에 이 단계는 자연스럽게 해결됩니다.
# 3. 결합 / 병합 (Combine)
# 	• 정렬된 두 개의 부분 배열을 하나의 정렬된 배열로 합병합니다.
# 	• 두 배열의 맨 앞 원소들을 서로 비교하여 더 작은 값을 새로운 배열에 먼저 넣는 방식으로 진행합니다. 이 과정을 전체 배열이 하나로 합쳐질 때까지 반복합니다.

# 방법 1 : 이해 위주 
# 전체 흐름 
# 1) 리스트를 반으로 나눔, 1개씩 남을 때 까지 계속 
# 2) 각각 다시 merge_sort() 함수로 정의 
# 3) 정렬된 두 리스트를 하나로 합친다. (merge)
#    이때 합치면서 정렬된 상태를 유지한다.

def merge_sort(a):
    n = len(a) 

    if n <= 1:
        return a 

    mid = n//2  # 중간을 기준으로 두 그룹으로 분할 

    # 참고 : 함수는 독립적인 공간을 갖는다. 아래의 g1, g2 는 서로 불간섭 
    g1 = merge_sort(a[:mid])   # 재귀 
    print(f'g1 : {id(g1)}', g1)
    g2 = merge_sort(a[mid:])   # 재귀 
    print(f'g2 : {id(g2)}', g2)

    # 두 그룹을 하나로 병합하기 위한 기억장소를 별도 사용 
    result = []
    while g1 and g2:
        print(g1[0],' ',g2[0])
        if g1[0] < g2[0]:
            result.append(g1.pop(0))
        else:
            result.append(g2.pop(0))

    # g1 과 g2 중 소진된것은 skip 
    while g1:
        result.append(g1.pop(0))

    while g2:
        result.append(g2.pop(0))

    return result



d = [6,8,3,1,2,4,7,5]
print(merge_sort(d))

print('---------------------')
# 방법 2 : 일반 알고리즘 
# 재귀 호출이 정렬된 리스트를 반환 
# 병합도 새 리스트를 만들어 반환 
# 원본 리스트는 그대로이고 정렬된 결과는 새 리스트에 저장 

def merge_sort2(a):
    if len(a) <= 1:
        return a 

    mid = len(a)  // 2 
    left = merge_sort2(a[:mid])
    print(f'left : {id(left)}',left)

    right = merge_sort2(a[mid:])
    print(f'right:{id(right)}',right)

    result = []
    i = j = 0 

    # 병합 
    while i < len(left) and j < len(right):
        if left[i] < right[j]: 
            result.append(left[i])
            i += 1 

        else:
            result.append(right[j])
            j += 1 

    # 남은 요소 추가 

    result += left[i:]
    result += right[j:]
    return result 

d = [6,8,3,1,2,4,7,5]
soited_d = merge_sort2(d)
print(soited_d)   # [1, 2, 3, 4, 5, 6, 7, 8]