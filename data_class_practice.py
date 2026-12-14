from dataclasses import dataclass


class check:
    @dataclass
    class UserDetails(): 
     name: str
     age: int


print(check.UserDetails('joe',23))