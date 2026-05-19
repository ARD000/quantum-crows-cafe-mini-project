import sys
import os

# os.path.dirname(__file__) gets the folder this test file lives in (tests/)
# os.path.join(..., '..', 'source') navigates up one level then into source/
# sys.path.insert(0, ...) tells Python to look there when resolving imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'source'))

import orders
from unittest.mock import patch

def test_add_order():

    conn = None
    orderlist = []

    user_inputs = [
        "James",
        "Somewhere",
        "12345",
        "y",   # after Coffee
        "n"    # after Cake
    ]

    fake_product_1 = {
        "id": 1,
        "name": "Coffee"
    }

    fake_product_2 = {
        "id": 2,
        "name": "Cake"
    }

    with patch("builtins.input", side_effect=user_inputs), \
         patch("orders._select_product_with_stock", side_effect=[
             (fake_product_1, 1),
             (fake_product_2, 1)
         ]), \
         patch("orders.db.decrement_product_quantity"), \
         patch("orders.couriers.select_courier", return_value="Courier 1"):
        
        #checking the order list is empty before we add anything to it
        assert len(orderlist) == 0
        assert orderlist == []

        orders.add_order(conn, orderlist)

    assert len(orderlist) == 1

    assert orderlist[0]["customer_name"] == "James"
    assert orderlist[0]["customer_address"] == "Somewhere"
    assert orderlist[0]["customer_phone"] == "12345"
    assert orderlist[0]["products"] == ["Coffee", "Cake"]

def test_view_orders(capsys):
    conn = None
    orderlist = [
        {
            "customer_name" : "test",
            "customer_address" : "Somewhere",
            "customer_phone" : "9999",
            "products" : "x",
            "courier" : "0",
            "status" : "Sent to Restaurant"
        }
    ]

    orders.view_orders(orderlist)
    captured = capsys.readouterr()
    assert "test" in captured.out

def test_delete_order(capsys):
    conn = None
    user_inputs = ["1"]

    orderlist = [
        {
            "customer_name" : "test",
            "customer_address" : "Somewhere",
            "customer_phone" : "9999",
            "products" : ["x"],
            "courier" : "0",
            "status" : "Sent to Restaurant"
        },

        {
            "customer_name" : "Johnnie",
            "customer_address" : "Nowhere",
            "customer_phone" : "23124",
            "products" : ["x", "x"],
            "courier" : "0",
            "status" : "Sent to Restaurant"
        },
    ]

    with patch("builtins.input", side_effect=user_inputs):
            orders.delete_order(orderlist)

    assert not any(order["customer_name"] == "Jack" for order in orderlist)
    assert any(order["customer_name"] == "test" for order in orderlist)
    captured = capsys.readouterr()

def test_update_existing_order_status(capsys):
    conn = None
    user_inputs = ["1", "Completed"]

    orderlist = [
        {
            "customer_name" : "test",
            "customer_address" : "Somewhere",
            "customer_phone" : "9999",
            "products" : ["x"],
            "courier" : "0",
            "status" : "Sent to Restaurant"
        },

        {
            "customer_name" : "Johnnie",
            "customer_address" : "Nowhere",
            "customer_phone" : "23124",
            "products" : ["x", "x"],
            "courier" : "0",
            "status" : "Sent to Restaurant"
        },
    ]

    with patch("builtins.input", side_effect=user_inputs):
        orders.update_existing_order_status(orderlist)

    assert orderlist[1]["status"] == "Completed"

def test_update_existing_orders():
    conn = None
    user_inputs = ["1", "status", "Completed"]

    orderlist = [
        {
            "customer_name" : "test",
            "customer_address" : "Somewhere",
            "customer_phone" : "9999",
            "products" : ["x"],
            "courier" : "0",
            "status" : "Sent to Restaurant"
        },

        {
            "customer_name" : "Johnnie",
            "customer_address" : "Nowhere",
            "customer_phone" : "23124",
            "products" : ["x", "x"],
            "courier" : "0",
            "status" : "Sent to Restaurant"
        },
    ]

    with patch("builtins.input", side_effect=user_inputs):
            assert orderlist[1]["status"] == "Sent to Restaurant"
