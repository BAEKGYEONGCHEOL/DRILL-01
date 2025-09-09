import turtle

while True:
    shape = input('Enter Shape: ')
    if shape == 'circle':
        turtle.circle(50)
    # c/c++과 다르게 else if가 아닌 elif를 사용한다.
    elif shape == 'triangle':
        turtle.forward(50); turtle.left(120)    # 문장과 문장을 구분하기 위해서는 ;(세미콜론)을 사용한다.
        turtle.forward(50); turtle.left(120)
        turtle.forward(50)
    elif shape == 'quit':
        break
    else:
        print('Wrong Shape')

turtle.bye()