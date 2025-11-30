# Naming conventions

"""
Starts with underscore (_) or letter (a-z A-Z)
followed by any number of digits, underscore or letter

var my_var index1, index_1 _var __var __lt__ all are legal names 

2. Cannot be reserved words 

None True False and or not for if while break paas continue global nonlocal... etc
"""

my_name = "Rahul"
my_age = 47
yourAge = 32 # wrong representation, should be camel case


"""
If the identifier starts with a single underscore (_), it is a convention to indicate that the 
identifier is private or for internal use 

Object named this way will not get imported by statements like from module import *

"""

_privatevar = r'c:\windows'
__thistoo = 23

"""
Identifiers starting with double underscore (__) are used to mangle class attributes, useful in inheritance chain

__my_var__ start and ends with double underscore: used for system defined names that have special meaning to 
the interpreter.  Don't invent them, stick to the ones that are predefined by python. E.g __init__,__lt__
"""

x = 10 
y = 30 
__gm__ = x**2
print(x<y)
print(x.__lt__(y))

print(__gm__)

"""
Naming conventions for 

1. package : short, all lowercase, preferably no underscores : dbutilies
2. Module : short, all lowercase, Can have underscors :db_utilities 
3. Classes : CapWords (Upper camel case) convention  : BankAccount
4. Functions : lowercase, words seperated by undercore (snake case) : open_account
5. Variables : snake case convention  : account_number
6. Constants : Uppercase, words seperated by underscore  MIN_BALANCE

Refer to PEP8 style guides
"""

