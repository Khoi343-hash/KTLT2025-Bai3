print("Sinh vien: Hoang Trong Khoi")
print("Ma so SV : 245752021610117")
print("###########################")
#################################
def get_sum(*num):
  tmp = 0
  for i in num:
    tmp += i
  return tmp

result = get_sum(1, 2, 3, 4, 5)
print(result)
