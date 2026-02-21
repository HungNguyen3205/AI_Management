from typing import Dict, List

# Giỏ hàng giả lập (theo session)
# Services/orders.py

cart = []

def add_to_cart(item: str, price: int = 0):
    cart.append({
        "item": item,
        "price": price
    })
    return {"message": "Đã thêm vào giỏ", "cart": cart}


def view_cart():
    return cart


def cart_total():
    return sum(i.get("price", 0) for i in cart)
