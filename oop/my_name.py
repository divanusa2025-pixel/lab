
class MyName:
    """Клас для створення об'єктів користувачів."""

    total_names = 0

    def __init__(self, name=None):
        """Ініціалізація об'єкта."""
        if name is None:
            name = "Anonymous"

        # Перевіряємо, чи ім'я містить лише літери
        if not isinstance(name, str) or not name.isalpha():
            raise ValueError("Ім'я може містити лише літери!")

        # Перша літера велика
        self.name = name.capitalize()

        # Збільшуємо кількість створених об'єктів
        MyName.total_names += 1
        self.my_id = MyName.total_names

    @property
    def whoami(self):
        """Повертає ім'я користувача."""
        return f"My name is {self.name}"

    @property
    def my_email(self):
        """Повертає електронну адресу."""
        return self.create_email()

    def create_email(self, domain="itcollege.lviv.ua"):
        """Створює електронну адресу з вибраним доменом."""
        return f"{self.name}@{domain}"

    def count_letters(self):
        """Підраховує кількість букв в імені."""
        return len(self.name)

    @property
    def full_name(self):
        """Повертає повну інформацію про користувача."""
        return f"User #{self.my_id}: {self.name} ({self.my_email})"

    def save_to_file(self, filename="users.txt"):
        """Додає інформацію про користувача у файл."""
        with open(filename, "a", encoding="utf-8") as file:
            file.write(self.full_name + "\n")

    @classmethod
    def anonymous_user(cls):
        """Створює анонімного користувача."""
        return cls("Anonymous")

    @staticmethod
    def say_hello(message="Hello to everyone!"):
        """Повертає привітання."""
        return f"You say: {message}"

print("Розпочинаємо створювати об'єкти!")

# Заміни YOUR_NAME на своє ім'я
names = ("Bohdan", "Marta", None, "Diana")

all_names = {
    f"user_{i}": MyName(name)
    for i, name in enumerate(names, start=1)
}

for name, me in all_names.items():
    print("-" * 40)
    print("Об'єкт:", name)
    print("Ім'я:", me.name)
    print("ID:", me.my_id)
    print("Хто я:", me.whoami)
    print("Email:", me.my_email)
    print("Кількість букв:", me.count_letters())
    print("Повна інформація:", me.full_name)
    print("Інший email:", me.create_email("gmail.com"))
    print("Привітання:", MyName.say_hello("Привіт!"))

    # Зберігаємо користувача у файл
    me.save_to_file()

print("-" * 40)
print("Кількість імен у списку:", len(names))
print("Кількість створених об'єктів:", MyName.total_names)

print("Роботу завершено!")