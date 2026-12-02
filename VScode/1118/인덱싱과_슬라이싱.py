###### 인덱싱
word = 'python'
print(word[0], word[2], word[5]) # p t n
print(word[-6], word[-4], word[-1]) # p t n
print("python"[2]) # t

word = "Strawberry Moon ~!"
# Son! (양수 인덱스로)
print(word[0] + word[13] + word[14] + word[17])

## 실습 1. 양수 인덱스로 글자 꺼내기

word = "SIGNAL"
print(word[0], word[2], word[5], sep=" / ")
# print(word[6]) # IndexError: string index out of range

word2 = "안녕하세요!"
# 안녕 ! (음수 인덱스로)
print(word2[-6] + word2[-5] + word2[-1])

##### 슬라이싱
word = "python"
# 양수 인덱스를 통한 슬라이싱
print(word[0:5]) #pytho
print(word[:4]) #pyth
print(word[1:]) #ytho
print(word[1:100]) #ytho 슬라이싱은 범위 밖 번호를 지정해도 error 발생 X
print(word[:]) #python

#음수 인덱스를 통항 슬라이싱
#뒤에서 세글자 hon
print(word[-3:]) #hon
#마지막글자 빼고 가져와보기
print(word[:-1]) #pytho

# 문자열[시작:끝:간격] - step 으로 건너뛰기
print(word[0::2]) #pto
print(word[::-1]) #nohtyp


## 실습 1. 구간 자르기
word = "SIGNAL"
print(word[0:3], word[2:5], sep=" / ")

## 실습2. ① 'temp_sensor' 저장 → ② 앞 4글자만 추출하기
practice2 = 'temp_sensor'
print(practice2[0:4]) # temp

## 실습3. ① 'temp_sensor' 저장 → ② _(언더바) 이후 모든글자 추출
practice3 = 'temp_sensor'
print(practice3[-6:]) # sensor

## 실습4. ① 'icecream' 저장 → ② 슬라이싱만을 이용해서 'crm' 추출
practice4 = 'icecream'
print(practice4[1::3]) # crm
