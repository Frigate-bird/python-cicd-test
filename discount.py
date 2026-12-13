def get_discount(price, user_type):
    if price <= 0:
        return 0  # Гілка 1: Некоректна ціна
    
    if user_type == "gold":
        return price * 0.2  # Гілка 2: VIP клієнт
    elif user_type == "silver":
        return price * 0.1  # Гілка 3: Постійний клієнт
    else:
        # Гілка 4: Звичайний клієнт (або помилка в типі)
        if price > 1000:
            return price * 0.05
        return 0