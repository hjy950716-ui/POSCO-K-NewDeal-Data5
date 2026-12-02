# ### 실습 3. 두 조건을 모두 만족하는지 검증하기

# # 1단계. 올바른 아이디와 비밀번호를 변수로 저장
# correct_id = "admin"
# correct_pw = "1234"

# # 2단계. 사용자 입력을 각각 받아 저장
# user_id = input("아이디를 입력하세요: ")
# user_pw = input("비밀번호를 입력하세요: ")

# # 3단계. 두 조건을 and로 묶어 확인
# if user_id == correct_id and user_pw == correct_pw:
#     print("로그인 성공")
# else:
#     print("로그인 실패")

### 실습 4. 세 값으로 설비 종합 상태 판정하기
# 1단계. 온도, 진동, 전류를 입력받아 저장
temp = float(input("온도를 입력하세요: "))
vibration = float(input("진동을 입력하세요: "))
current = float(input("전류를 입력하세요: "))

# 2단계. 온도 > 80 또는 진동 > 4.0이면 즉시 위험
if temp > 80 or vibration > 4.0:
    print("위험: 즉시 정지")

# 3단계. 위험이 아닐 때 전류 > 60 and 온도 > 70이면
elif current > 60 and temp > 70:
    print("주의: 부하 점검")

# 4단계. 진동 > 2.5이면
elif vibration > 2.5:
    print("주의: 진동 관찰")

# 5단계. 모든 조건에 해당하지 않으면 정상
else:
    print("정상")