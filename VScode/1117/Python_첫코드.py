print("한관우")
print(180)

# 메모를 하고 싶어요 (주석)
# 주석 단축키 ctrl + /

# 숫자 출력해보기
print(75)
print(2.33)
print(-100)


# 문자 출력해보기
print("파이썬 배우기")
print('python dis good')

# 여러 값 함께 출력 -> 글짜, 숫자를 자유롭게 섞을 수 있음.
print("온도:",75)
print("설비",1,"번 상태","정상")

# 숫자 연산 해보기
print(75+5) #80
print(75-5) #70
print(10*3) #30
print(10/4) #2.5
print((75+80)/2) #77.5

# 실습 - 측정값 출력 안내

# 1번 설비 측정값
print("=== 1번 설비 측정값 ===")

# 온도 출력
print("온도(℃):", 75)

# 진동 출력
print("진동(mm/s):", 2.3)

# 에러 발생시켜 보기!
#1) NameError: 정의하지 않은 이름을 썼을 때
# print(안녕하세요) # -> NameError
# NameError: name '안녕하세요' is not defined
print("안녕하세요") # -> 따옴표로 감싸서 해결할 수 있다.

# 2) SyntaxError: 문법이 틀렸을 때 (따옴표, 괄호의 짝이 안맞을 때)
# SyntaxError: '(' was never closed
# print("온도():", 82 -> SyntaxError, 괄호가 안닫혔음
print("온도(): ", 82) # -> 괄호를 닫아서 에러 해결

# 실습 - 오류 하나씩 고치기

# 1) NameError: 정의하지 않은 이름을 사용했을 때
# print(온도, 75) -> NameError
# NameError: name '온도' is not defined
print("온도", 75)  # -> 따옴표로 감싸서 해결


# 2) SyntaxError: 괄호가 닫히지 않았을 때
# print("진동", 2.3 -> SyntaxError
# SyntaxError: '(' was never closed
print("진동", 2.3)  # -> 괄호를 닫아서 해결


# 3) SyntaxError: 문법이 틀렸을 때
# print("압력": 4.0) -> SyntaxError
# SyntaxError: invalid syntax
print("압력:", 4.0)  # -> 콜론(:)을 따옴표 안으로 넣고 쉼표 추가