"""Bài 3: Animal và Dog minh họa quan hệ kế thừa đơn giản."""


class Animal:
    def __init__(self, name: str) -> None:
        self.name = name


class Dog(Animal):
    def speak(self) -> str:
        return f"{self.name}: woof"


# Câu hỏi tự luận: vì sao Dog 'là một' Animal?
# Khi nào việc kế thừa là không cần thiết?
