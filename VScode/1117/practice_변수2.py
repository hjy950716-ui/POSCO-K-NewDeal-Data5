## 실습 5. 변수 값 바꿔가며 추적하기

# 1단계: x에 10을 저장하고 출력
x = 10
print(x)

# 2단계: x에 x + 5를 다시 저장하고 출력
x = x + 5
print(x)

# 3단계: x에 x * 2를 다시 저장하고 출력
x = x * 2
print(x)


## 실습 6. 두 변수 값 옮기고 바꾸기

# 1단계: a에 100을 저장
a = 100

# 2단계: b에 a를 복사
b = a

# 3단계: a만 999로 변경
a = 999

# 4단계: a와 b를 각각 출력해 비교
print(a)
print(b)


## 실습 7. 일부러 오류 내고 고치기

# 1단계: 변수를 만들기 전에 먼저 출력해 보기
# print(test_temp)  # -> NameError: name 'test_temp' is not defined

# 2단계: 오류를 보고 변수를 만든 뒤 다시 출력
test_temp = 25
print(test_temp)  # -> 25 출력

# 3단계: 대소문자를 다르게 써서 오류 만들기
score = 90
# print(Score)  # -> NameError: name 'Score' is not defined

# 4단계: 철자(대소문자)를 맞춰 고치기
print(score)  # -> 90 출력


## 실습 8. 주석으로 변수 설명 달기

# 1단계: temp 변수에 단위 주석 달기
temp = 25  # 온도(섭씨)

# 2단계: count 변수에 의미 주석 달기
count = 3  # 뒤에 센서 개수를 붙임

# 3단계: 줄 맨 앞에 #을 붙여 코드 잠시 끄기
# temp = 100

# 4단계: print로 값 확인
print(temp)


## 실습 9. 값 예측 미니 퀴즈

# 1단계: x에 5를 저장
x = 5

# 2단계: x에 10을 다시 저장
x = 10

# 3단계: x에 x + 1을 저장
x = x + 1

# 4단계: 최종 x 값을 예상한 뒤 출력
print(x)


## 실습 10. 정보 카드 만들기

# 1단계: 주제를 하나 고르기
# 주제: 설비 카드

# 2단계: 글자 변수와 숫자 변수를 각각 만들기
name = "센서A"
temp = 25

# 3단계: 제목 글자를 먼저 출력
print("설비")

# 4단계: 나머지 변수들을 이어서 출력
print(name)
print(temp)


## 실습 11. 변수 이름 다듬기

# 1단계: 의미 없는 이름의 코드 살펴보기
# a = 25
# b = 3

# 2단계: 값의 의미를 영어 단어로 옮기기
# 온도: temp
# 개수: count

# 3단계: 여러 단어는 밑줄로 잇기 (snake_case)
device_temp = 25
sensor_count = 3

# 4단계: 바꾼 이름으로 출력해 확인
print(device_temp)
print(sensor_count)


## 실습 12. 변수 한 줄 만들기 도전

# 1단계: 한 줄에 변수 세 개 만들기
x, y, z = 1, 2, 3

# 2단계: 한 줄에 변수 두 개 만들기
width, height = 4, 3

# 3단계: 각 변수를 출력해 확인
print(width)
print(height)

# 4단계: width 밑변, height 높이를 가진 삼각형의 넓이 구하기
print("삼각형의 넓이:", width * height / 2)