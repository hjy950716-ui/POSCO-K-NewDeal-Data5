#### 문자열_심화 실습
# 1번. 주어진 데이터 저장
data1 = " pump-07 | 08:30 | TEMP=085.5C | STATUS=normal "
data2 = "PUMP_07,09:00,92.0C,WARNING"

# 2번. 구분자에 맞춰 분리
data1 = data1.split("|")
data2 = data2.split(",")

# 3번. 설비 코드 대문자 통일 및 -를 _로 변경
eqp1 = data1[0].strip().upper().replace("-", "_")
eqp2 = data2[0].strip().upper().replace("-", "_")

# 4번. 시간 데이터 정리
time1 = data1[1].strip()
time2 = data2[1].strip()

# 5번. 온도 단위 제거 후 실수형으로 변환
temp1 = float(data1[2].strip().replace("TEMP=", "").replace("C", ""))
temp2 = float(data2[2].strip().replace("C", ""))

# 6번. 상태 데이터를 소문자로 통일
status1 = data1[3].strip().replace("STATUS=", "").lower()
status2 = data2[3].strip().lower()

# 7번. 설비 코드 일치 여부 확인
same_eqp = eqp1 == eqp2

# 8번. 온도 변화량 계산
temp_diff = temp2 - temp1

# 9번. 온도 상승률 계산
temp_rate = (temp_diff / temp1) * 100

# 10번. 동일 설비이고 온도가 6도 이상 상승했는지 확인
rapid_rise = same_eqp and temp_diff >= 6

# 11번. 예상 결과 출력
print("===== 센서 데이터 비교 =====")
print(f"설비 코드: {eqp1}")
print(f"최초 측정: {time1} / {temp1}°C / {status1}")
print(f"최근 측정: {time2} / {temp2}°C / {status2}")
print()
print(f"동일 설비 여부: {same_eqp}")
print(f"온도 변화량: {temp_diff}°C")
print(f"온도 상승률: {temp_rate:.2f}%")
print(f"온도 급상승 여부: {rapid_rise}")