class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        # Базовый метод, который будет переопределен в подклассах
        raise NotImplementedError("Каждое животное должно определить свой звук!")

    def introduce(self):
        # Этот метод использует speak(), но не знает, как именно он реализован
        return f"Меня зовут {self.name}, и я говорю {self.speak()}"

class Dog(Animal):
    def speak(self):
        return "гав!"  # Собаки лают

class Cat(Animal):
    def speak(self):
        return "мяу!"  # Кошки мяукают

# Создаем животных и вызываем один и тот же метод
dog = Dog("Бобик")
cat = Cat("Мурка")

print(dog.introduce())

print(cat.introduce())


# Полиморфизм в действии - одинаковая обработка разных объектов
# Мы можем работать со списком животных, не зная, какие они!
animals = [Dog("Рекс"), Cat("Барсик"), Dog("Шарик")]
print("Животные представляются:")

for animal in animals:
    print(f"- {animal.introduce()}")



