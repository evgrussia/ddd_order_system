from abc import ABC
import uuid


class DomainEntity(ABC):
    """
    Базовый класс для всех сущностей домена.
    Сущности имеют идентификатор и сравниваются по нему.
    """

    def __init__(self, id: uuid.UUID = None):
        self._id = id or uuid.uuid4()

    @property
    def id(self) -> uuid.UUID:
        return self._id

    def __eq__(self, other):
        if not isinstance(other, type(self)):
            return False
        return self.id == other.id

    def __hash__(self):
        return hash(self.id)

    def __repr__(self):
        return f"{self.__class__.__name__}(id={self.id})"