import uuid
from dataclasses import dataclass


@dataclass(frozen=True)
class ProductId:
    """
    Value Object для идентификатора продукта.
    Оборачивает UUID для обеспечения типобезопасности.
    """
    value: uuid.UUID

    @classmethod
    def generate(cls) -> 'ProductId':
        """Генерация нового идентификатора"""
        return cls(uuid.uuid4())

    @classmethod
    def from_string(cls, value: str) -> 'ProductId':
        """Создание из строки"""
        return cls(uuid.UUID(value))

    def __str__(self) -> str:
        return str(self.value)