import copy

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return f"{self.name}, {self.age} yosh"

# Shallow copy
person1 = Person("Ali", 25)
person2 = copy.copy(person1)

person2.name = "Vali"
person2.age = 30

print("Person1:", person1)
print("Person2:", person2)

# Deep copy
person3 = Person("Hasan", 35)
person4 = copy.deepcopy(person3)

person4.name = "Husan"
person4.age = 40

print("\nPerson3:", person3)
print("Person4:", person4)
```

Koddan ma'lumot olinganda, shu narsa payqarilsa: 

- Shallow copy: Person2 va Person1 bir xil yoshga ega bo'lishadi, lekin Person2 ismiga Vali deb o'zgartiriladi. Person1 ismiga ham Vali deb o'zgartiriladi. 
- Deep copy: Person4 va Person3 bir xil yoshga ega bo'lishadi, lekin Person4 ismiga Husan deb o'zgartiriladi. Person3 ismiga ham Husan deb o'zgartiriladi.
