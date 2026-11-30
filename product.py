def get_product_info(p_id, name, price, quantity):
    return {
        "product-id": p_id,
        "name": name,
        "price": price,
        "quantity": quantity
    }

if __name__ == "__main__":
    print(get_product_info("123", "laptop", 19.99, 10))
from product import get_product_info

def test_get_product_info():
    result = get_product_info("123", "laptop", 19.99, 10)
    expected = {
        "product-id": "123",
        "name": "laptop",
        "price": 19.99,
        "quantity": 10
    }
    assert result == expected
    