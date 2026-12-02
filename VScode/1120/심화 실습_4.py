# 실습 4. 숫자 5개의 중앙값 찾기

# 1단계. 숫자 5개를 입력받아 리스트 만들기
numbers = list(map(int, input("숫자 5개 입력: ").split()))

# 2단계. 원래 리스트를 변경하지 않고 정렬
sorted_numbers = sorted(numbers)

# 3단계. 정렬된 리스트 출력
print("정렬 결과:", sorted_numbers)

# 4단계. 가운데 숫자 출력
print("중앙값:", sorted_numbers[2])