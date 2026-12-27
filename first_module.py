import  math

"this is a module ---> the main is in this module"
"""
    __name__ = '__main__'
"""

print("Welcome to our first module --> Made with love <3 ")

num  = 10

def say_hello(name : str) -> None:
    print(f"Hello {name}")

say_hello("Noha, You are Ashtar Katkoooooooooot")

# some lines must be run only inside this module
if __name__ == "__main__":
    say_hello("Noha, You are Ashtar Katkoooooooooot")

def sum_numbers(num1 : int, num2 : int) -> int:
    say_hello(num1)
    print(math.pi)
    return num1 + num2


print("------------------------")
# print(__name__)