



matrix = [[j for j in range(5)]  for i in range(3)]
# print(matrix)



# yield  в Python — ключевое слово для создания генераторов


def fibonacci(n):
    a,b=0,1
    yield a
    for i in range(n-1):
        a,b=b,a+b
        yield a

#print(fibonacci(10))
fib = fibonacci(10)

for i in range(10):
    print(next(fib))



def count_down(n):
    while n>0:
        print(n)
        yield n
        n-=1


gen = count_down(5)
#next(gen)
#next(gen)
#next(gen)
#next(gen)
#next(gen)




def fibonacci1(n,a=0,b=1):
    for i in range(n-1):
        a,b=b,a+b
    return b
    
print(fibonacci1(10))



numbers = {x: ("четное" if x%2==0 else "нечетное" ) for x in range(1,22)}


for index, value in numbers.items():
    n = {}
    if index%3==0:
        n.update({index:value})
        print(n)