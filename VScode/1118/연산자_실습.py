### 실습 1. 사칙연산 계산기
# 1단계. 두 정수 저장
a = 17
b = 5

# 2단계. 사칙연산 계산
print(a + b) # 22
print(a - b) # 12
print(a * b) # 85
print(a / b) # 3.4

# 3단계. 거듭제곱 및 나눗셈 계산
print(a // b) # 3
print(a % b) # 2
print(a ** b) # 1419857


### 실습 2. 평균과 도형 계산
# 1단계. 숫자 3개 입력받기
a = int(input("첫 번째 숫자: "))
b = int(input("두 번째 숫자: "))
c = int(input("세 번째 숫자: "))

# 2단계. 평균 계산
average = (a + b + c) / 3
print("평균:", average) # 5.0

# 3단계. 정사각형 넓이 계산
area = a ** 2
print("정사각형 넓이:", area) # 16

# 4단계. 직육면체 부피 계산
volume = a * b * c
print("직육면체 부피:", volume) # 120


### 실습 5. 설비 지표 계산
# 1단계. 전체 생산량과 불량 수량 저장
total = 500
defect = 23

# 2단계. 불량률 계산
defect_rate = defect / total * 100
print("불량률:", defect_rate, "%") # 4.6 %

# 3단계. 가동 시간과 전체 시간 저장
running_time = 21
total_time = 24

# 4단계. 가동률 계산
running_rate = running_time / total_time * 100
print("가동률:", running_rate, "%") # 87.5 %


### 실습 6. 시간 변환
# 1단계. 전체 시간 저장
total_minutes = 500

# 2단계. 시간 계산
hours = total_minutes // 60

# 3단계. 남은 분 계산
minutes = total_minutes % 60

# 4단계. 결과 출력
print(hours, "시간", minutes, "분") # 8 시간 20 분


### 실습 7. 프로그램 실행시간 계산하기
# 1단계. 전체 실행시간 저장
total_seconds = 98765

# 2단계. 일 계산
days = total_seconds // 86400

# 3단계. 시간 계산
hours = (total_seconds % 86400) // 3600

# 4단계. 분 계산
minutes = (total_seconds % 3600) // 60

# 5단계. 초 계산
seconds = total_seconds % 60

# 6단계. 결과 출력
print(days, "일", hours, "시간", minutes, "분", seconds, "초")
# 1 일 3 시간 26 분 5 초


### 실습 8. 정상범위와 다중센서 판정
# 1단계. 온도 변수 저장
temperature = 85

# 2단계. 온도 정상범위 확인
temp_ok = temperature >= 60 and temperature <= 90

# 3단계. 압력 변수 저장
pressure = 5

# 4단계. 압력 정상범위 확인
pressure_ok = pressure >= 3 and pressure <= 7

# 5단계. 모든 센서 정상 여부 확인
all_ok = temp_ok and pressure_ok

# 6단계. 결과 출력
print("온도 정상:", temp_ok) # True
print("압력 정상:", pressure_ok) # True
print("모두 정상:", all_ok) # True
