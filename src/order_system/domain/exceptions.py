"""
Доменные исключения
"""

class DomainException(Exception):
    """Базовое исключение для доменных ошибок"""
    pass

class InvalidOrderOperation(DomainException):
    """Исключение для некорректных операций с заказом"""
    pass