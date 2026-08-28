# //////////////////////// 1013

a,b,c = map(int, input('digite aqui: ').split())

maior_ab = (a+b+(abs(a-b)))/2



if maior_ab < c:
    print(f'{c} eh o maior')
elif maior_ab==a:
    print(f'{a} eh o maior')
else:
    print(f'{b} eh o maior')
