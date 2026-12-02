'''
if 조건:
    조건이 참일때 실행될 문장1
    조건이 참일때 실행될 문장2
    조건이 참일때 실행될 문장3
--------
if 조검:
    조건이 참일때 실행될 문장
else:
    조건이 거짓일때 실행될 문장
--------
if 조건1:
조건1이 참일때 실행될 문장
elif 조건2:
    조건1이 거짓이고, 조건2가 참일때 실행될 문장
else:
    조건1, 조건2가 모두가 거짓일 때 실행될 문장
여기에서 실행되는 문장은 조건의 참/거짓과 상관없이 실행됨
'''

# score = int(input("점수를 입력해주세요(자연수로)"))
# if score >= 60:
#     print("합격입니당")
# else:
#     print("불합격입니다!")
# print("조건문과 관련없이 실행되는 문장입니다.")

########### 실습 1. 조건 하나로 나이 판정하기

# # 1단계. 나이를 정수로 입력받아 변수에 저장
# age = int(input("나이를 입력하세요: "))

# # 2단계. 비교 연산자로 20세 이상 조건식 만들기
# if age >= 20:
#     # 3단계. 조건이 참일 때 출력
#     print("성인입니다")
# else:
#     # 3단계. 조건이 거짓일 때 출력
#     print("미성년자입니다")

# score = int(input("점수를 입력해주세요(자연수로)"))
# # 90점 이상일 때 우수
# # 70점 이상일 때 보통
# # 그 아래일 때 미흡
# if score >= 90:
#     print("우수")
# elif score >=70:
#     print("보통")
# else:
#     print("미흡")

# ########### 실습 2
# score = int(input("점수를 입력해주세요: "))
# # 90점 이상일 때 A
# # 80점 이상일 때 B
# # 70점 이상일 때 C
# # 60점 이상일 때 D
# # 그 아래일 때 F
# if score >= 90:
#     print("A")
# elif score >= 80:
#     print("B")
# elif score >= 70:
#     print("C")
# elif score >= 60:
#     print("D")
# else:
#     print("F")

# temp = 78
# vib = 3.5
# # 온도가 60 초과, 진동이 3 초과라면 -> 위험합니다.
# # 온도가 60 초과, 진동이 3 이하라면 -> 주의하세요.
# # 온도가 60 미만 -> 정상입니다.
# if temp > 60:
#     if vib > 3:
#         print("위험합니다.")
#     else:
#         print("주의하세요.")    
# else:
#     print("정상입니다.")

# ==========================================
#### 삼항 연산자
# # number가 짝수인지 홀수인지 판단하는 프로그램
# # if-else 문을 통해서 작성해보기
# result1=""
# number = 100

# if number%2 == 0:
#     result1 = "짝수"
# else:
#     result1 = "홀수"

# print(result1) # 홀수 or 짝수 출력

# # 참일때값 if 조건 else 거짓일때값
# result2 = "짝수" if number%2 == 0 else "홀수"
# print(result2)
# # print("짝수입니다.") if number%2 == 0 else print("홀수입니다.")


# #### match ~ case 문
# color = input("red, yellow, green 중 하나를 작성해주세요.").strip()
# # red -> 퇴장입니다.
# # yellow -> 경고입니다.
# # green -> 통과입니다.
# # 위 세개에 해당하지 않는다면 -> 잘못된 값이 들어왔습니다.
# match color:
#     case "red" | "RED":
#         print("퇴장입니다.")
#     case "yellow":
#         print("경고입니다.")
#     case "green":
#         print("통과입니다.")
#     case _:
#         print("잘못된 값이 들어왔습니다!")

# # 설비코드, 온도, 상태
# data = ["PUMP-01", 85, "WARNING"]
# # {설비명}: 온도{}도, 주의상태입니다.

# match data:
#     case [name, temp, "WARNING"]:
#         print(f'{name}: 온도 {temp}도, 주의상태입니다.')
#     case [name, temp, "NORMAL"]:
#         print(f'{name}: 온도 {temp}도, 정상상태입니다.')

'''
match 변수:
    case 변수값1:
        변수==변수값1일 때 실행할 문장
    case 변수값2:
        변수==변수값2일 때 실행할 문장
    case 변수값3:
        변수==변수값3일 때 실행할 문장
    case _:
        변수가 변수값1, 변수값2, 변수값3 모두 아닐때 실행할 문장
        if-else 문에서 else 에 해당하는 조건
'''