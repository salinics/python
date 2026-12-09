"""###list
"""

l=[2,4,5,6,7]
print(l)
print(type(l))

l.extend([10,12,15])
print("updated list",l)

for i in l:
  print(i)

l2=[]
for i in l:
  n=int(i)
  l2.append(n)
print(l2)

"""###Dictionary"""

di={"name":"john","age":25,"address":"new york"}
print(type(di))
print(di)

di.update({"phone":1234567890})
print(di)

"""### set"""

s={1,2,3,4,5}
print(type(s))
print(s)

s.add(6)
print("add number",s)

s.remove(3)
print("remaining number",s)

"""###tuple"""

t=(1,2,3,4)
print(type(t))
print(len(t))
