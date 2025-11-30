# a = 2
# if a < 5 :
#     print("Less")
# print("End of program")

# a = 2
# if a <5:
#     print("a<5")
# else:
#     print("a>5")


# wrong code. Dont show
# a,b,c=30,20,30

# if a <= b and a<=c:
#     print("a is less")
# elif a<=b and a>=c:
#     print("b is less")
# else:
#     print("C")
    
# Ternary operator

a = 10 
b = 20 


result = a+b if a<b else b-a
print("the result is {}".upper().format(result))


print("The address or id of a b and c are {} {} and {} respectively".format(id(a),id(b),id(10)))

# Representing floating point values in diferent format 



a= 1.321
b = 5.4
c = 7.98989898989

print(f"a = {a:.2f} b = {b:.3f} c={c:5f}")

"""

⭐ Format Explanation
Format	Meaning
:.2f	2 decimal places
:.3f	3 decimal places
:.1f	1 decimal
:8.2f	width 8, 2 decimals
:.0f	round to nearest integer


"""
a = 7.873483274827827382783
print(f'{a:8.5f}')
print(f'{a:-0f}')

print(f"{a:20.2f}")
print(f"{b:<100.3f}")
print(f"{c:^10.2f}")

# Integer formatting

x =42
print(f'This is {x:05d}')


# ✅ 3. Thousand Separators


price = 1234567.89
print(f"{price:,.2f}")   # 1,234,567.89

text = "Python"
print(f"{text:>100}")   # right align
print(f"{text:<100}")   # left align
print(f"{text:^100}")   # center align
