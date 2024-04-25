class N:
 a = 5
 @staticmethod
 def d():
  global a 
  a = 95
  print("A =  ",a)
  return a
y = N()
print("A = ",N.d())


