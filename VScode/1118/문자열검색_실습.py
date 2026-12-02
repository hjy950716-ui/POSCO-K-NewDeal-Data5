# 문자열 검색 종합실습

# 주어진 문자열
text = "NORMAL-WARNING-NORMAL-ERROR-WARNING"

# 1단계. WARNING이 몇 번 나타나는지 출력
print("1번:", text.count("WARNING"))

# 2단계. NORMAL이 몇 번 나타나는지 출력
print("2번:", text.count("NORMAL"))

# 3단계. ERROR가 몇 번 나타나는지 출력
print("3번:", text.count("ERROR"))

# 4단계. 첫 번째 WARNING의 시작 위치 구하기
first_idx = text.find("WARNING")
print("4번:", first_idx)

# 5단계. 두 번째 WARNING의 시작 위치 구하기
second_idx_1 = text.find("WARNING", first_idx + 1)
second_idx_2 = text.rfind("WARNING")
print("5번:", second_idx_1, second_idx_2)

# 6단계. 첫 번째 WARNING의 끝 위치와 두 번째 WARNING의 시작 위치 사이 글자 수 구하기
first_end = first_idx + len("WARNING")
between_count = second_idx_1 - first_end
print("6번:", between_count)

# 7단계. 두 WARNING 사이에 들어 있는 문자열 추출하기
between_text = text[first_end:second_idx_1]
print("7번:", between_text)

# 8단계. 추출한 문자열에 ERROR가 포함되어 있는지 확인하기
error_check = "ERROR" in between_text
print("8번:", error_check)