import pytest
from customer import Customer
from coffee import Coffee
from order import Order

def test_order_init():
    customer = Customer("Grace")
    coffee = Coffee("Macchiato")
    order = Order(customer, coffee, 7.0)
    assert order.customer == customer
    assert order.coffee == coffee
    assert order.price == 7.0

def test_order_customer_validation():
    coffee = Coffee("Flat White")
    with pytest.raises(TypeError):
        Order("not a customer", coffee, 5.0)

def test_order_coffee_validation():
    customer = Customer("Henry")
    with pytest.raises(TypeError):
        Order(customer, "not a coffee", 5.0)

def test_order_price_validation():
    customer = Customer("Ivy")
    coffee = Coffee("Affogato")
    with pytest.raises(TypeError):
        Order(customer, coffee, "not a number")
    with pytest.raises(ValueError):
        Order(customer, coffee, 0.5)
    with pytest.raises(ValueError):
        Order(customer, coffee, 11.0)
