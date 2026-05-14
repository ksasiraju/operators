Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#arthematic
a=2
b=4
print(a+b)
6
print(a-b)
-2
print(a&b)
0
print(a*b)
8
print(a**b)
16
print(a/b)
0.5
print(a//b)
0
print(a+b,a-b,a*b)
6 -2 8
a+=b
a
6
b
4
b+=a
b
10
a=5
b=8
a+=b
a
13
b
8
#assignment
a-=b
a
5
b
8
a*=b

a
40
b
8
a//=b
a
5
b
8
a&=b
a
0
b
8
a//=b
a
0
b
8
a/b
0.0
a
0
b
8
a=30
b=40
b+=a
b
70
b*=a
b
2100
b//=a
b
70
a
30
b/=a
b
2.3333333333333335
a
30
b**=a
b
109472127630.68822
a
30
b&&=a
SyntaxError: invalid syntax
b
109472127630.68822
a

b^=a
Traceback (most recent call last):
  File "<pyshell#59>", line 1, in <module>
    b^=a
TypeError: unsupported operand type(s) for ^=: 'float' and 'int'
b-=a
b
109472127600.68822
a
30
b
109472127600.68822
5
b%=a
b
0.6882171630859375
a
30
b%%=a
SyntaxError: invalid syntax
b\
   a
SyntaxError: invalid syntax
#comparision operators
a=4
b=9
a>b
False
a<b
True
a>=b
False
a<=b
True
a!=b
True
a==b
False
#logical operators
a=-4
a=4
a=6
a<b and b>a
True
a>b and b<a
False
a>=b and b<=b
False
a<b or a>b
True
a>b or a<b
True
a!=b or a!=b
True
a!=b and a==b
False
not TRUE
Traceback (most recent call last):
  File "<pyshell#90>", line 1, in <module>
    not TRUE
NameError: name 'TRUE' is not defined. Did you mean: 'True'?
notTrue
Traceback (most recent call last):
  File "<pyshell#91>", line 1, in <module>
    notTrue
NameError: name 'notTrue' is not defined
not True
False
not False
True
not and
SyntaxError: invalid syntax
#identify operators\
a=6
if type(a) is int:
    print("it is True")

    
it is True
if type(a) is not int:
    print("true")

    
a="sasi"
>>> if type(a) is int:
...     print("it is true")
... 
...     
>>> if type(a)  is str:
...     print("it is true")
... 
...     
it is true
>>> if type(a) is not int:
...     print("true")
... 
...     
true
>>> a<=b
Traceback (most recent call last):
  File "<pyshell#115>", line 1, in <module>
    a<=b
TypeError: '<=' not supported between instances of 'str' and 'int'
>>> #membership operators
>>> a=2,3,4,5,6,7,8,9,10
>>> if 10 in a:
...     print(10)
... 
...     
10
>>> if 220 in a:
...     print(20)
... 
...     
>>> if 20 not in a:
...     print(20)
... 
...     
20
>>> a="sasi","surya"
>>> if "shek" in a:
... 
...     print("shek")
... 
...     
>>> if "raju" not in a:
...     print("raju")
... 
...     
raju
