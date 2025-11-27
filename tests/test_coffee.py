import pytest
from customer import Customer
from coffee import Coffee
from order import Order

def test_coffee_init():
    coffee = Coffee("Latte")
    assert coffee.name == "Latte"

def test_coffee_name_validation():
    with pytest.raises(TypeError):
        Coffee(123)
    with pytest.raises(ValueError):
        Coffee("AB")

def test_coffee_orders():
    coffee = Coffee("Espresso")
    customer = Customer("Alice")
    order = customer.create_order(coffee, 4.0)
    assert len(coffee.orders()) == 1
    assert coffee.orders()[0] == order

def test_coffee_customers():
    coffee = Coffee("Cappuccino")
    customer1 = Customer("Bob")
    customer2 = Customer("Charlie")
    customer1.create_order(coffee, 5.0)
    customer2.create_order(coffee, 6.0)
    customer1.create_order(coffee, 5.5)
    customers = coffee.customers()
    assert len(customers) == 2
    assert customer1 in customers
    assert customer2 in customers

def test_coffee_num_orders():
    coffee = Coffee("Mocha")
    customer = Customer("Diana")
    customer.create_order(coffee, 7.0)
    customer.create_order(coffee, 8.0)
    assert coffee.num_orders() == 2

def test_coffee_average_price():
    coffee = Coffee("Americano")
    customer = Customer("Eve")
    customer.create_order(coffee, 3.0)
    customer.create_order(coffee, 4.0)
    assert coffee.average_price() == 3.5

def test_coffee_average_price_no_orders():
    coffee = Coffee("Frappuccino")
    assert coffee.average_price() == 0.0
