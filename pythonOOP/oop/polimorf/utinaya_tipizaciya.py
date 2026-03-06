class Duck:
    def swim(self):
        return "Утка плавает"

    def sound(self):
        return "Кря-кря!"

class Person:
    def swim(self):
        return "Человек плывет"

    def sound(self):
        return "Привет!"

# Эта функция работает с ЛЮБЫМ объектом, у которого есть методы swim() и sound()
# Не важно какого он класса!
def make_it_swim_and_sound(entity):
    print(f"Плавание: {entity.swim()}")
    print(f"Звук: {entity.sound()}")

# Утка и человек - совершенно разные классы, но функция работает с обоими
duck = Duck()
person = Person()

print("Утка:")

make_it_swim_and_sound(duck)



print("\nЧеловек:")


make_it_swim_and_sound(person)


