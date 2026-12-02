## 실습 1. 여러 자료형 변수 만들기

# 1단계. 정수(int) count 변수 만들기
count = 3

# 2단계. 실수(float) temp 변수 만들기
temp = 25.5

# 3단계. 문자열(str) name 변수 만들기
name = "센서A"

# 4단계. 불린(bool) is_ok 변수 만들기
is_ok = True

# 5단계. 생성한 변수 모두 출력
print(count)
print(temp)
print(name)
print(is_ok)


## 실습 2. type()으로 자료형 확인하기

# 1단계. count의 자료형 확인
print(type(count))

# 2단계. temp의 자료형 확인
print(type(temp))

# 3단계. name의 자료형 확인
print(type(name))

# 4단계. is_ok의 자료형 확인
print(type(is_ok))


## 실습 3. 자료형 맞히기 퀴즈

# 1단계. 100의 자료형 예측하기
# 100은 정수이므로 int

# 2단계. 100.0의 자료형 예측하기
# 100.0은 실수이므로 float

# 3단계. "100"의 자료형 예측하기
# "100"은 문자열이므로 str

# 4단계. type()으로 셋 다 확인하기
print(type(100))
print(type(100.0))
print(type("100"))


## 실습 4. 문자열 숫자와 숫자 비교하기

# 1단계. 진짜 숫자끼리 더하기
print(80 + 70)

# 2단계. 글자 숫자끼리 더하기
print("80" + "70")

# 3단계. 두 자리 글자 숫자 더하기
print("10" + "20")

# 4단계. 두 결과의 차이 확인하기
print(10 + 20)
print("10" + "20")


## 실습 5. bool 값 만들어 확인하기

# 1단계. 3이 2보다 큰지 확인하기
print(3 > 2)

# 2단계. 5와 5가 같은지 확인하기
print(5 == 5)

# 3단계. 값을 비교하는 type의 자료형 출력하기
print(type(3 > 2))
print(type(5 == 5))


## 실습 6. 변수의 자료형 변경하기

# 1단계. 정수 변수를 선언하고 자료형 출력하기
a = 100
print(type(a))

# 2단계. 정수를 실수로 재할당하여 자료형 출력하기
a = 100.5
print(type(a))

# 3단계. 숫자를 글자로 재할당하여 자료형 출력하기
a = "100"
print(type(a))


## 실습 7. 직접 자료형 표현하기

# 1단계. device_temp 변수 선언하기
device_temp = 25.5

# 2단계. check_count 변수 선언하기
check_count = 10

# 3단계. device_name 변수 선언하기
device_name = "센서A"

# 4단계. is_normal 변수 선언하기
is_normal = True

# 선언한 변수 모두 출력하기
print(device_temp)
print(check_count)
print(device_name)
print(is_normal)