a = "Python"

result = list(a)

print(result)
print(type(result))


a = (10,20,30)
result = list(a)
print(result)


a = [10, 20, 30]
result = tuple(a)
print(result)
print(type(result))


a = [("name", "Abhi"), ("age", 25)]
result = dict(a)
print(result)
print(type(result))


# int()	Convert to integer	"int(""10"")"
# float()	Convert to float	"float(""10.5"")"
# str()	Convert to string	str(100)
# bool()	Convert to boolean	bool(1)
# list()	Convert to list	"list(""ABC"")"
# tuple()	Convert to tuple	tuple([1,2])
# set()	Convert to set	set([1,1,2])
# dict()	Convert to dictionary	"dict([(""a"",1)])"


try:
    a = int(input("Enter a number: "))
    print(a)

except ValueError:
    print("Please enter a valid integer")



# try:
#     input1 = int(input("Enter 1st input: "))
#     input2 = int(input("Enter 2nd input: "))

#     result = input1 / input2

#     print(f"Result is {result}")

# except ZeroDivisionError:
#     print("The second input cannot be zero")

# except ValueError:
#     print("Please enter valid numbers")




try:
    a = int("hello")

except ValueError as e:
    print("Error occurred:", e)