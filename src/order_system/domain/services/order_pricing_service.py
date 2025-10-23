from decimal import Decimal
from ..aggregates.order import Order
from ..value_objects.money import Money


class OrderPricingService:
    """
    Доменный сервис для расчетов цен.
    Содержит логику, которая не принадлежит конкретному агрегату.
    """

    def calculate_discounted_total(
            self,
            order: Order,
            discount_percentage: Decimal
    ) -> Money:
        """Рассчитать итоговую сумму со скидкой"""
        if discount_percentage < 0 or discount_percentage > 100:
            raise ValueError("Discount percentage must be between 0 and 100")

        total = order.total_amount
        discount_amount = total * (discount_percentage / 100)
        discounted_total = total - discount_amount

        # Не позволяем итоговой сумме быть отрицательной
        return discounted_total if discounted_total.amount > 0 else Money(0)

    def apply_volume_discount(self, order: Order, threshold: Money, discount: Decimal) -> Money:
        """
        Применить скидку за объем покупки.
        Скидка применяется если общая сумма превышает порог.
        """
        total = order.total_amount
        if total.amount >= threshold.amount:
            return self.calculate_discounted_total(order, discount)
        return total