
#==========LIST(MUTABLE) PRACTICE===========

list=["chinna",2,1,3]
print(list.pop())
print(list.index(1))
list.remove("chinna")
list.insert(-1,'chinna')
print(list)

for i in range(len(list)):
  if(list[i]!=1):
    list[i]=1

print(list)

list1=[1]
print(type(list1))
#============TUPLE(IMMUTABLE) PRAC================

tuple=(1,2)
print(type(tuple))
print(tuple)


