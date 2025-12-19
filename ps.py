# write a program that reads two words A and B and check if the second word B is the last part of the first word A

a=input('enter :')
b=input('enter :')

len_a=len(a)
len_b=len(b)

check=True

if len_b>len_a:
  print('sory not exist')
else:
  while(len_b>0):
    if b[len_b-1]!=a[len_a-1]:
      check=False
      break
    len_b=len_b-1
    len_a=len_a-1
if check:
  print('yes')
else:
  print('no')