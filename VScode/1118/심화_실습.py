### 실습 심화. 인증 코드 검증 프로그램

# 1단계. 인증 코드 입력받기
code = input("인증 코드를 입력해주세요: ")

# 2단계. 인증 코드가 SEC-로 시작하는지 확인
code_start = code.startswith("SEC-")
print("1번 조건 만족?", code_start)

# 3단계. 인증 코드의 전체 길이가 15자인지 확인
code_length = len(code) == 15
print("2번 조건 만족?", code_length)

# 4단계. 인증 코드의 연도가 2026인지 확인
code_year = code[4:8] == "2026"
print("3번 조건 만족?", code_year)

# 5단계. 마지막 문자가 X 또는 Y인지 확인
code_end = code.endswith("X") or code.endswith("Y")
print("4번 조건 만족?", code_end)

# 6단계. 세 번째 항목의 네 자리 숫자가 1000~9999 사이인지 확인
code_number = code[9:13].isdigit() and 1000 <= int(code[9:13]) <= 9999
print("5번 조건 만족?", code_number)

# 7단계. 하이픈(-)이 정확히 3개인지 확인
code_hyphen = code.count("-") == 3
print("6번 조건 만족?", code_hyphen)

# 8단계. 모든 조건을 만족하는지 확인
result = (code_start and code_length and code_year
          and code_end and code_number and code_hyphen)

print("7번 모든 조건 만족?", result)

# 9단계. 최종 인증 결과 출력
print("8번 최종 인증 결과:", result)