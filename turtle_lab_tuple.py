import turtle

# 아래의 list에는 3개의 변수가 저장된 3개의 tuple이 들어있다.
# list 안의 tuple의 3개의 값이 각각 x, y, z가 되는 것이다.
for x,y,r in [(200, 200, 50), (-200, -200, 30), (100, 100, 50)]:
    turtle.penup()
    turtle.goto(x,y)
    turtle.pendown()
    turtle.circle(r)
    turtle.write(str((x,y)))