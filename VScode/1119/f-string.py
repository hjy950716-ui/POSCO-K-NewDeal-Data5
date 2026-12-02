name = '홍길동'
age = 25
# 홍길동님은 25살입니다.
sentence = name + '님은 ' + str(age) + "살입니다."
print(sentence)
sentence2 = f'{name}님은 {age}살입니다.'
print(sentence2)

code = 'EQP-001'

print(f'설비 코드 {code} 점검 완료: 온도 {25}도')
hours = 3
print(f'총 가동 시간(분): {hours*60}분')

value = 3.141592
print(f"PI 소수점둘째자리까지: {value:.2f}")
print(f"PI 소수점넷째자리까지: {value:.4f}")

### 실습
# 1번. 설비명·온도를 변수로 저장 후 f-string으로 출력
name = "PUMP A"
temp = 25.5
print(f"1번: 설비명은 {name}이고, 온도는 {temp}도입니다.")
# 결과: 1번: 설비명은 PUMP A이고, 온도는 25.5도입니다.

# 2번. 세 점수를 변수로 저장 후 평균 계산
score1 = 80
score2 = 90
score3 = 85
print(f"2번: 평균 점수는 {(score1 + score2 + score3) / 3}점입니다.")
# 결과: 2번: 평균 점수는 85.0점입니다.

# 3번. 측정값을 소수점 첫 번째, 두 번째 자리까지 출력
value = 87.456
print(f"3번 소수점 첫째 자리: {value:.1f}")
print(f"3번 소수점 둘째 자리: {value:.2f}")
# 결과: 3번 소수점 첫째 자리: 87.5
# 결과: 3번 소수점 둘째 자리: 87.46

# 4번. 문자열 분리 후 공백 제거 및 소수점 둘째 자리까지 출력
data = '  5 , sensor_2 , WARNING , 0.78912  '
data = data.strip().split(",")
data = [x.strip() for x in data]
print(data)
# 결과: ['5', 'sensor_2', 'WARNING', '0.78912']
print(f"{data[0]} {data[1]} {data[2]} {float(data[3]):.2f}")
# 결과: 5 sensor_2 WARNING 0.79