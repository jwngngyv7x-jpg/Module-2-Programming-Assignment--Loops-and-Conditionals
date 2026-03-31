Python 3.14.3 (v3.14.3:323c59a5e34, Feb  3 2026, 11:41:37) [Clang 16.0.0 (clang-1600.0.26.6)] on darwin
Enter "help" below or click "Help" above for more information.
secret = 7
guess = 5
if guess < secret:
    print("too low")
elif guess > secret:
    print("too high")
else:
    print("just right")

too low
small = true
Traceback (most recent call last):
  File "<pyshell#9>", line 1, in <module>
    small = true
NameError: name 'true' is not defined. Did you mean: 'True'?
small = True
green = False
if small and green:
    print("pea")
elif small and not green:
    print("cherry")
elif not small and green:
    print("pumpkin")
else:
    print("watermelon")

    
cherry
values = [3, 2, 1, 0]
for value in values:
    print(value)

    
3
2
1
0
guess_me = 7
number = 1
while True:
    if number < guess_me:
        print("too low")
    elif number == guess_me:
        print("found it!)
              
SyntaxError: unterminated string literal (detected at line 5)
guess_me = 7
              
number = 1
              
while True:
    if number < guess_me:
        print("too low")
    elif number == guess_me:
        print("found it!")
        break
    else:
        print("oops")
        break
    number += 1

    
too low
too low
too low
too low
too low
too low
found it!
>>> guess_me = 5
>>> for number in range(10):
...     if number < guess_me:
...         print("too low")
...     elif number == guess_me:
...         print("found it!")
...         break
...     else
...     
SyntaxError: expected ':'
>>> guess_me = 5
... for number in range(10):
...     if number < guess_me:
...         print("too low")
...     elif number == guess_me:
...         print("found it!")
...         break
...     else:
...         
SyntaxError: multiple statements found while compiling a single statement
>>> guess_me = 5
>>> for number in range(10):
...     if number < guess_me:
...         print("too low")
...     elif number == guess_me:
...         print("found it!")
...         break
...     else:
...         print("oops")
...         break
... 
...     
too low
too low
too low
too low
too low
found it!
