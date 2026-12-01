try:
    number = int('banana')
except ValueError:
    print('ValueError: The string does not represent an integer.')
else:
    print(number)
finally:
    print("Let's try another one...")

try:
    fruit = banana
except NameError:
    print('NameError: The variable banana has not been defined.')
else:
    print(fruit)
finally:
    print("Let's try another one...")

try:
    total = 5 + '10'
except TypeError:
    print('TypeError: An integer and a string cannot be added together.')
else:
    print(total)
finally:
    print("Let's try another one...")

try:
    compiled_code = compile('print(5', '<example>', 'exec')
except SyntaxError:
    print('SyntaxError: The print statement is missing a closing parenthesis.')
else:
    print(compiled_code)
finally:
    print("Let's try another one...")
