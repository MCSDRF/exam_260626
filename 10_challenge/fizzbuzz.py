"""
We will use this script to teach Python to absolute beginners
The script is an example of Fizz-Buzz implemented in Python

The FizzBuzz problem: 
For all integers between 1 and 99 (include both):
    # print fizz for multiples of 3
    # print buzz for multiples of 5 
    # print fizzbuzz for multiples of 3 and 5"
"""

def fizzbuzz(max_num):
    "This method implements FizzBuzz"
    # Google for 'range in python' to see what it does
    for i in range(1, max_num):
        # % or modulo division gives you the remainder 
        if i % 3 == 0 and i % 5 == 0:
            print(i, "fizzbuzz")
        elif i % 3 == 0:
            print(i, "fizz")
        elif i % 5 == 0:
            print(i, "Buzz")
            # В главном файле используется import fizzbuzz, 
            # а затем вызывается fizzbuzz(100) как функция. 
            # Но fizzbuzz - это модуль (файл), а не функция. 
            # Модули нельзя вызывать как функции. 
            # Изменен импорт на from fizzbuzz import fizzbuzz, 
            # чтобы импортировать функцию из модуля.