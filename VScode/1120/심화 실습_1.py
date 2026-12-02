# 실습 1. 두 번째로 큰 숫자 찾기

# 1단계. 정수 5개를 공백으로 구분하여 입력받기
numbers = list(map(int, input("숫자 5개 입력: ").split()))

# 2단계. 중복된 숫자 제거
numbers = list(set(numbers))

# 3단계. 내림차순으로 정렬
numbers.sort(reverse=True)

# 4단계. 두 번째로 큰 숫자 출력
print("두 번째로 큰 숫자:", numbers[1])