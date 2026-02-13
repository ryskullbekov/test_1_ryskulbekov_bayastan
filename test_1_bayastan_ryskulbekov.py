
while True:
    red = 'красныйred'
    green = 'зёленыйgreen'
    yellow = 'жёлтыйyellow'
    data = input('Введите цвет например зёленый , красный ,жёлтый: ').lower()
    if data == 'выход' :
        break
    if data in red:
        print(f'Цвет {data} стойте!')
    elif data in green:
        print(f'Цвет {data} идите!')
    elif data in yellow:
        print(f'Цвет {data} приготовьтесь')
    else:
        print(f'Вы ввели неверный запрос!')
























