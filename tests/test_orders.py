import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'source'))

import orders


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


# --- add_order ---

def test_add_order_no_couriers(mocker, capsys):
    mocker.patch('orders.db.get_all_couriers', return_value=[])
    conn = mocker.MagicMock()
    orders.add_order(conn)
    output = capsys.readouterr().out
    assert "No couriers available." in output


def test_add_order_success(mocker):
    mocker.patch('orders.db.get_all_couriers', return_value=[
        {"id": 1, "name": "Alice", "phone": "07000111222"},
        {"id": 2, "name": "Bob",   "phone": "07999888777"},
    ])
    mocker.patch('orders._select_product_with_stock', side_effect=[
        ({"id": 1, "name": "coffee", "price": 3.50, "quantity": 10}, 2),
        (None, None),
    ])
    mock_create = mocker.patch('orders.db.create_complete_order', return_value=42)
    mocker.patch('builtins.input', side_effect=["James", "Somewhere", "12345", "1", "n"])
    conn = mocker.MagicMock()
    orders.add_order(conn)
    mock_create.assert_called_once_with(
        conn, "James", "Somewhere", "12345", 1,
        [{"product_id": 1, "quantity": 2}]
    )


def test_add_order_no_products_in_basket(mocker, capsys):
    mocker.patch('orders.db.get_all_couriers', return_value=[
        {"id": 1, "name": "Alice", "phone": "07000111222"},
        {"id": 2, "name": "Bob",   "phone": "07999888777"},
    ])
    mocker.patch('orders._select_product_with_stock', return_value=(None, None))
    mock_create = mocker.patch('orders.db.create_complete_order')
    mocker.patch('builtins.input', side_effect=["James", "Somewhere", "12345", "1"])
    conn = mocker.MagicMock()
    orders.add_order(conn)
    output = capsys.readouterr().out
    assert "No products added. Order cancelled." in output
    mock_create.assert_not_called()


# --- delete_order ---

def test_delete_order_success(mocker, capsys):
    mocker.patch('orders.db.get_all_orders', return_value=[
        {"id": 1, "customer_name": "James", "customer_address": "Somewhere", "customer_phone": "12345", "courier": "Alice", "status": "Preparing", "products": ["Coffee x1"]},
        {"id": 2, "customer_name": "Johnnie", "customer_address": "Nowhere", "customer_phone": "23124", "courier": "Bob", "status": "Delivered", "products": ["Tea x2", "Cake x1"]},
    ])
    mock_delete = mocker.patch('orders.db.delete_order_in_db')
    mocker.patch('builtins.input', return_value="1")
    conn = mocker.MagicMock()
    orders.delete_order(conn)
    mock_delete.assert_called_once_with(conn, 1)
    output = capsys.readouterr().out
    assert "James" in output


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


# --- update_existing_order_status ---

def test_update_order_status_success(mocker, capsys):
    mocker.patch('orders.db.get_all_orders', return_value=[
        {"id": 1, "customer_name": "James", "customer_address": "Somewhere", "customer_phone": "12345", "courier": "Alice", "status": "Preparing", "products": ["Coffee x1"]},
        {"id": 2, "customer_name": "Johnnie", "customer_address": "Nowhere", "customer_phone": "23124", "courier": "Bob", "status": "Delivered", "products": ["Tea x2", "Cake x1"]},
    ])
    mocker.patch('orders.db.get_all_order_statuses', return_value=[
        {"id": 1, "name": "Preparing"},
        {"id": 2, "name": "Delivered"},
    ])
    mock_update = mocker.patch('orders.db.update_order_status')
    mocker.patch('builtins.input', side_effect=["1", "2"])
    conn = mocker.MagicMock()
    orders.update_existing_order_status(conn)
    mock_update.assert_called_once_with(conn, 1, 2)
    output = capsys.readouterr().out
    assert "Delivered" in output


def test_update_order_status_invalid_order(mocker, capsys):
    mocker.patch('orders.db.get_all_orders', return_value=[
        {"id": 1, "customer_name": "James", "customer_address": "Somewhere", "customer_phone": "12345", "courier": "Alice", "status": "Preparing", "products": ["Coffee x1"]},
        {"id": 2, "customer_name": "Johnnie", "customer_address": "Nowhere", "customer_phone": "23124", "courier": "Bob", "status": "Delivered", "products": ["Tea x2", "Cake x1"]},
    ])
    mock_update = mocker.patch('orders.db.update_order_status')
    mocker.patch('builtins.input', return_value="99")
    conn = mocker.MagicMock()
    orders.update_existing_order_status(conn)
    mock_update.assert_not_called()
    output = capsys.readouterr().out
    assert "Invalid order ID." in output


def test_update_order_status_no_orders(mocker, capsys):
    mocker.patch('orders.db.get_all_orders', return_value=[])
    conn = mocker.MagicMock()
    orders.update_existing_order_status(conn)
    output = capsys.readouterr().out
    assert "No orders available." in output