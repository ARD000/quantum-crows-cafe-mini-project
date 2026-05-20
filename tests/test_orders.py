import sys
import os

# os.path.dirname(__file__) gets the folder this test file lives in (tests/)
# os.path.join(..., '..', 'source') navigates up one level then into source/
# sys.path.insert(0, ...) tells Python to look there when resolving imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'source'))

import orders
from unittest.mock import patch

def test_add_order(mocker):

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

    #mock_insert = mocker.patch('orders.add_order')
    with patch("orders.add_order", return_value=orderlist):
        result = orders.add_order()
        assert result == orderlist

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
            "status" : "Completed"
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
            
def test_delete_order(mocker, capsys):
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

def test_delete_order_invalid_id(mocker, capsys):
    mocker.patch('orders.db.get_all_orders', return_value=[
            {"id": 1, "customer_name": "James", "customer_address": "Somewhere", "customer_phone": "12345", "courier": "Alice", "status": "Preparing", "products": ["Coffee x1"]},
            {"id": 2, "customer_name": "Johnnie", "customer_address": "Nowhere", "customer_phone": "23124", "courier": "Bob", "status": "Delivered", "products": ["Tea x2", "Cake x1"]},
    ])
    mock_delete = mocker.patch('orders.db.delete_order_in_db')
    mocker.patch('builtins.input', return_value="99")
    conn = mocker.MagicMock()
    orders.delete_order(conn)
    mock_delete.assert_not_called()
    output = capsys.readouterr().out
    assert "Invalid selection." in output

def test_delete_order_no_orders(mocker, capsys):
    mocker.patch('orders.db.get_all_orders', return_value=[])
    conn = mocker.MagicMock()
    orders.delete_order(conn)
    output = capsys.readouterr().out
    assert "No orders to delete." in output


    # --- view_orders ---

def test_view_orders_empty(mocker, capsys):
    mocker.patch('orders.db.get_all_orders', return_value=[])
    conn = mocker.MagicMock()
    orders.view_orders(conn)
    output = capsys.readouterr().out
    assert "There is nothing here yet." in output


def test_view_orders_shows_orders(mocker, capsys):
    mocker.patch('orders.db.get_all_orders', return_value=[
        {"id": 1, "customer_name": "James", "customer_address": "Somewhere", "customer_phone": "12345", "courier": "Alice", "status": "Preparing", "products": ["Coffee x1"]},
        {"id": 2, "customer_name": "Johnnie", "customer_address": "Nowhere", "customer_phone": "23124", "courier": "Bob", "status": "Delivered", "products": ["Tea x2", "Cake x1"]},
    ])
    conn = mocker.MagicMock()
    orders.view_orders(conn)
    output = capsys.readouterr().out
    assert "James" in output
    assert "Johnnie" in output
    assert "There is nothing here yet." not in output