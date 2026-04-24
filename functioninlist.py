Python 3.15.0a6 (tags/v3.15.0a6:15b216f, Feb 11 2026, 12:54:03) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
num = [5,10,20,30]
num.append(40)
num
[5, 10, 20, 30, 40]
num.extend(50)
Traceback (most recent call last):
  File "<pyshell#3>", line 1, in <module>
    num.extend(50)
TypeError: 'int' object is not iterable
a =[50,60,70]
num.extend(a)
nym
Traceback (most recent call last):
  File "<pyshell#6>", line 1, in <module>
    nym
NameError: name 'nym' is not defined. Did you mean: 'num'?
num
[5, 10, 20, 30, 40, 50, 60, 70]
num.append(a)
num
[5, 10, 20, 30, 40, 50, 60, 70, [50, 60, 70]]
#insert()     #insert(index,object)
num.pop() # remove the list
[50, 60, 70]
[50, 60, 70]
[50, 60, 70]
num
[5, 10, 20, 30, 40, 50, 60, 70]
num.insert(4,25)
num
[5, 10, 20, 30, 25, 40, 50, 60, 70]
num.insert(14,25)
num
[5, 10, 20, 30, 25, 40, 50, 60, 70, 25]
len(num)
10
num[35]
Traceback (most recent call last):
  File "<pyshell#19>", line 1, in <module>
    num[35]
IndexError: list index out of range
x=num.pop() #standard version to acces element, if we cant insert any location it removes the last elemnt which is added
x
25
>>> num
[5, 10, 20, 30, 25, 40, 50, 60, 70]
>>> y = num.pop(4)
>>> y
25
>>> num
[5, 10, 20, 30, 40, 50, 60, 70]
>>> num.remove(20) # it removes the direct object or value
>>> num
[5, 10, 30, 40, 50, 60, 70]
>>> # if the multiple value it is always remove first value
>>> num.remove(30,2,8)
Traceback (most recent call last):
  File "<pyshell#29>", line 1, in <module>
    num.remove(30,2,8)
TypeError: list.remove() takes exactly one argument (3 given)
>>> TypeError: list.remove() takes exactly one argument (3 given)
SyntaxError: invalid syntax
>>> num.inser(2,30)
Traceback (most recent call last):
  File "<pyshell#31>", line 1, in <module>
    num.inser(2,30)
AttributeError: 'list' object has no attribute 'inser'. Did you mean: 'insert'?
>>> num.insert(2,30)
>>> num.inser(5,30)
Traceback (most recent call last):
  File "<pyshell#33>", line 1, in <module>
    num.inser(5,30)
AttributeError: 'list' object has no attribute 'inser'. Did you mean: 'insert'?
>>> 
>>> num.insert(5,30)
>>> num.insert(7,30)
>>> num.insert(10,2)
>>> num
[5, 10, 30, 30, 40, 30, 50, 30, 60, 70, 2]
>>> num.index(30)
2
>>> num.index(30,0,len(num))
2
>>> num.index(30,0,10)
2
>>> num.index(30,4,10)
5
>>> num.count(30)
4
