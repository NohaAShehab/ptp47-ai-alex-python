
from .validations import is_int
def sum_num(num1 :int , num2 : int)-> int|None :
    if is_int(num1) and is_int(num2):
        return num1 + num2
    return None


print(sum_num(5, 6))