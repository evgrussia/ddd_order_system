from dataclasses import dataclass


@dataclass(frozen=True)
class Address:
    """
    Value Object для адреса доставки.
    Иммутабельный и не имеет идентификатора.
    """
    street: str
    city: str
    postal_code: str
    country: str

    def __post_init__(self):
        # Инварианты адреса
        if not all([self.street, self.city, self.postal_code, self.country]):
            raise ValueError("All address fields are required")
        if len(self.postal_code) < 3:
            raise ValueError("Postal code is too short")

    def __str__(self) -> str:
        return f"{self.street}, {self.city}, {self.postal_code}, {self.country}"