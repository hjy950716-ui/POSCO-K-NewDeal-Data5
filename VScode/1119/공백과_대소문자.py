######## 문자열의 대소문자 #########
word = 'python'
sentence = 'I Love python'

# upper(), lower()
# capitalize(), title()
print(word.upper()) # PYTHON
print(sentence.upper()) # I LOVE PYTHON
print(word.count('p')) # 1, 원본 문자열은 변경되지 않음.

print("normal".upper())
print("WARNING".lower())
print("WARNING 경고".lower()) # warning 경고 (한글이나 특수문자는 그대로 유지)
print("python is good. i have an apple.".capitalize())
# Python is good. i have an apple.

print("python is good. i have an apple.".title())
# Python Is Good. I Have An Apple.
print("hong gil-dong".title()) # Hong Gil-Dong

print('apple'.lower()=='Apple'.lower()) #True

# isupper(), islower()
print('Apple'.islower(),'Apple'.isupper()) # False False
print('apple'.islower()) # True
print('APPLE'.isupper()) # True

#### 실습
# 1번. 'ready' 대문자로 바꾸기
print("1번:", 'ready'.upper())

# 2번. 'WARNING' 소문자로 바꾸기
print("2번:", 'WARNING'.lower())

# 3번. 'kim chul soo' 성과 이름 각각 첫 글자 대문자로 바꾸기
print("3번:", 'kim chul soo'.title())

# 4번. 'fault', 'FAULT' 각각 저장 후 동등비교하여 같다는 결과 확인하기
word1 = 'fault'
word2 = 'FAULT'
print("4번:", word1.lower() == word2.lower())

# 5번. 'ABC', 'abc', 'Abc' 각각 islower(), isupper() 검사하기
print("5번 ABC:", 'ABC'.islower(), 'ABC'.isupper())
print("5번 abc:", 'abc'.islower(), 'abc'.isupper())
print("5번 Abc:", 'Abc'.islower(), 'Abc'.isupper())

# 6번. Sensor_LOG.CSV 소문자로 변경 후 sensor로 시작하는지, .csv로 끝나는지 확인
filename = 'Sensor_LOG.CSV'
filename = filename.lower()
print("6번 소문자 변환:", filename)
print("6번 sensor로 시작?", filename.startswith('sensor'))
print("6번 .csv로 끝남?", filename.endswith('.csv'))

####### 문자열 공백 처리 #######
# strip(): 앞뒤 공백 제거 
# lstrip(): 앞쪽 공백제거, rstrip(): 뒤쪽 공백 제거
sentence = '  안녕하세요. 저는 allie입니다.    '
print(sentence+"!!")
print(sentence.strip()+"!!")
print(sentence.lstrip()+"!!")
print(sentence.rstrip()+"!!")

print("========= 절취선 ==========".strip("="))

# allie를 대문자로 -> 결과
# 앞뒤공백 제거
# 문자 개수를 세기
print(sentence.upper())
print(sentence.upper().strip())
print(len(sentence.upper().strip()))

### 실습
# 7번. '  가동중 ' 변수로 저장 후 [가동중] 출력하기
text7 = '  가동중 '
print("7번:", "[" + text7.strip() + "]")

# 8번. ' 대기 ' 변수로 저장 후 [대기 ] / [ 대기] 각각 출력하기
text8 = ' 대기 '
print("8번:", "[" + text8.lstrip() + "]")
print("8번:", "[" + text8.rstrip() + "]")

# 9번. '***경고****' 저장 후 * 제거하여 경고만 출력하기
text9 = '***경고****'
print("9번:", text9.strip("*"))

# 10번. '  WARNING ' -> 'warning' 체이닝으로 출력하기
text10 = '  WARNING '
print("10번:", text10.strip().lower())

