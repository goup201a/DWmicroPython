a = (5)
b = (5,) # , 때문에 
print(type(a))
print(type(b))
print(len(b)) # 리스트의 글자 수나 데이터의 길이를 반환하는 함수


a_tuple = (1, 2, 3, "hello")
print("a_tuple:", a_tuple)
print(type(a_tuple))

b_tuple = 2, 3, 4, "hello" # 튜플은 소괄호가 아니라 나누는 기본 문법이 ,임
print("b_tuple:", b_tuple) # 따라서 정상 작동
print(type(b_tuple))

# 튜플 인덱싱 및 슬라이싱 
print("b_tuple[0]:", b_tuple[0])
print("b_tuple[:2]:", b_tuple[:2]) # 인덱스 두번 째까지 프린트 함

# 튜플은 값을 변경할 수 없음
# b_tuple[0] = 10 