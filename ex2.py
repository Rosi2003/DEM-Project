x = lambda a: a*2
print(x(5))

x = lambda a,b:a*b+1
print(x(9,6))

#2024 - 04)a)
f = lambda a,b,c: b**2 -4*a*c
print(f(1,3,2))

lst = [1,2,3,4,5,6]
ls = [x**2+1 for x in lst]
print(ls)

ls = [1,2,3,4,]
ls2 = [x*5 for x in ls if x%2==0]
print(ls2)

