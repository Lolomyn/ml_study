from collections import Counter, defaultdict
import numpy as np
import pandas as pd

def main():
    i = 3
    # Решение задач
        
    # name = 'Mark'
    # age = 17
    # id_student = True
    # print(name, age, id_student)
    
    # jar_count = total_money / price
    
    # tasks_all = tasks_my + tasks_friend
    
    # tasks = {}
    # tasks["Полить цветы"] = 1
    # tasks["Покормить кота"] = 0
    # tasks["Забрать посылку"] = 1
    # tasks["Почитать книгу по программированию"] = 2
    # tasks["Ответить на письмо двоюродной тети"] = 3
    
    # print("Есть срочные дела") if 0 in tasks.values() else print("Можно отдохнуть")
        

def num_py():
    pass


def pan_das():
    df = pd.read_csv('train.csv')
    # # Чтение первых 5 строк
    # print(df.head())
    
    # # Вывод первых трех дат через запятую и пробел
    # three_date = df.loc[0:2]['datetime']
    # for i in three_date:
    #     print(i, end=', ')
    
    # # Типы колонок
    # print(df.dtypes)
    
    # # count, mean, std, min, 25%, 50%, 75%, 100%, max
    print(df.describe())    
    
    # #
    

def circle_square(radius):
    return 3.14 * radius ** 2

def create_dict():
    d = defaultdict(str)
    print(d)
    d[1] = 1
    print(d)
    print(d['2'])
    print(d)
    
    
def count_it(it):
    print(Counter(it))


def zip_(list_a, list_b):
    zip_list = []
    if len(list_a) > len(list_b):
        for i in range(len(list_b)):
            zip_list.append((list_a[i], list_b[i]))
    else:
        for i in range(len(list_a)):
            zip_list.append((list_a[i], list_b[i]))
            
    return zip_list


class BaseFigure:
    n_dots = None
    
    def __init__(self):
        self.validate()
    
    def area(self):
        raise NotImplemented("Override this method")
    
    def validate(self):
        raise NotImplemented("Override this method")
    
    
def create_triangle():
    triangle = Triangle(3, 4, 5)
    
    print(triangle.validate())
    print(triangle.area())
    
    
class Triangle(BaseFigure):
    n_dots: int = 3
    
    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c
        self.p = (self.a + self.b + self.c) / 2
        
        super().__init__()
    
    def area(self):
        return f'Triangle square is equal {(self.p * (self.p - self.a) * 
             (self.p - self.b) * (self.p - self.c)) ** 0.5}'
    
    def validate(self):
        if self.a <= 0 or self.b <= 0 or self.c <= 0:
            raise ValueError("Sides must be positive numbers")
        
        if not (self.a + self.b > self.c and 
                self.a + self.c > self.b and 
                self.b + self.c > self.a):
            raise ValueError("Triangle inequality does not hold")
        
        return self.a, self.b, self.c
 
 
def create_rectangle():
    rectangle = Rectangle(5, 10)
    
    print(rectangle.validate())
    print(rectangle.area())
    
       
class Rectangle(BaseFigure):
    n_dots = 4
    
    def __init__(self, a, b):
        self.a = a
        self.b = b
        
        super().__init__()
        
    def validate(self):
        if self.a <= 0 or self.b <= 0:
            raise ValueError("Sides must be positive numbers")
        
        return self.a, self.b
        
    def area(self):
        return f'Rectangle square is equal {self.a * self.b}'
    

def create_circle():
    circle = Circle(7)
    
    print(circle.validate())
    print(circle.area())
    

class Circle(BaseFigure):
    n_dots = float('inf')
    
    def __init__(self, r):
        self.r = r
        
        super().__init__()
        
    def validate(self):
        if self.r <= 0:
            raise ValueError("Radius must be a positive number")
        
        return self.r
    
    def area(self):
        return f'Circle square is equal {3.14 * self.r ** 2}'
    
    
    
def create_vector():
    v1 = Vector([1, 2, 3])
    v2 = Vector([4, 5, 6])
    
    v3 = v1 + v2
    print(v3)
    
    v4 = v1 * v2
    print(v4)
    
    v5 = v1 * 10
    print(v5)
    
    v6 = 10 * v2
    print(v6)
    
    v7 = Vector([-12, 5])
    print(abs(v7))
    
    v8 = Vector([1, 2, 3])
    print(v1 == v2)
    print(v1 == v8)

class Vector:
    def __init__(self, coords):
        self.coords = coords
        
    def __add__(self, other):
        if len(self.coords) != len(other.coords):
            raise ValueError(f"left and right lengths differ: {len(self.coords)} != {len(other.coords)}")
        
        result_coords = [a + b for a, b in zip(self.coords, other.coords)]
        
        return Vector(result_coords)
    
    def __mul__(self, other):
        result = 0
        
        if isinstance(self, Vector) and isinstance(other, Vector):
            for a, b in zip(self.coords, other.coords):
                result += a * b
                
            return result

        elif isinstance(self, Vector) and isinstance(other, (int, float)):
            result_coords = [coord * other for coord in self.coords]
            
            return Vector(result_coords)
        
        return NotImplemented
        
    def __rmul__(self, other):
        if isinstance(other, (int, float)):
            result_coords = [coord * other for coord in self.coords]
            
            return Vector(result_coords)
        
        return NotImplemented
    
    def __abs__(self):
        result = 0
        
        for a in self.coords:
            result += a ** 2
            
        return result ** 0.5
    
    def __eq__(self, other):
        if not isinstance(other, Vector):
            return False
        
        if len(self.coords) != len(other.coords):
            return False
        
        for a, b in zip(self.coords, other.coords):
            if a != b:
                return False
        
        return True
        
     
    def __str__(self):
        return f"{self.coords}"
        
        
class ParsesCookies:
    def cookies(self):
        return self.request.get("cookies", {})
    
    def is_authed(self):
        cookies_dict = self.cookies()
        return "auth_key" in cookies_dict
    
class ParsesBody:
    def body(self):
        return self.request.get("body", "")
    
class ParsesHeaders:
    def headers(self):
        return self.request.get("headers", {})
    
    def need_json(self):
        headers_dict = self.headers()
        return headers_dict.get("content-type") == "application/json"
        

class Handler:
    pass
       
         
def parse_it():
    request = {
        "cookies": {
            'key_1': 'value_1', 
            'key_2': 'value_2', 
            'auth_key': 'auth_value'
        },
        
        "body": "a long time ago, in a Galaxy far, far away",
        
        "headers": {
            "content-type": "application/json", 
            "Accept": "application/json"
        }
    }
    
    handler = Handler(request)

        
         
if __name__ == "__main__":
    pass
    # create_vector()
    # create_triangle()
    # create_circle()
    # create_rectangle()
    
    #pan_das()
    # main()
    # count_it([1, 1, 3, 2, 1, 23, 41, 2, 2, 12, 1])
    # create_dict()
    # print(circle_square(3))
    # print(zip_([1, 5, 3, 8, 35], [2, 7, 9]))
    # zip_obj = zip([1, 5, 3, 8, 35], [2, 7, 9])
    
    # for i in zip_obj:
    #     print(i)
    
    
