import turtle

count = 12
# 파이썬은 조건에 괄호를 사용하지 않아도 된다. 써도 되지만 안쓰는 것이 관례이다.
while count > 0:
    # 파이썬은 c/c++과 다르게 {}를 사용하지 않고 들여쓰기(indentation)를 통해 블록을 정의한다.
    turtle.forward(100)
    turtle.left(30)
    count -= 1  # 파이썬은 --/++ 연산자가 없다.
# 파이썬은 c/c++과 다르게 while/else가 붙는다.
else:
    print('count is zero')

turtle.exitonclick()