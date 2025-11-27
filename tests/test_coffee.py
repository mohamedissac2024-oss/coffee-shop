import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from customer import Customer
from coffee import Coffee
from order import Order
import pytest

def test_coffee_orders_and_customers():
    coffee = Coffee("Espresso")
    c1 = Customer("Alice")
    c2 = Customer("Bob")
    order1 = c1.create_order(coffee, 3.0)
    order2 = c2.create_order(coffee, 4.0)
    assert set(coffee.customers()) == {c1, c2}
    assert coffee.num_orders() == 2
    assert coffee.average_price() == 3.5
