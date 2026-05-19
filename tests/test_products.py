import sys
import os

# os.path.dirname(__file__) gets the folder this test file lives in (tests/)
# os.path.join(..., '..', 'source') navigates up one level then into source/
# sys.path.insert(0, ...) tells Python to look there when resolving imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'source'))

# MagicMock: a fake object we can pass in place of a real db connection
# mocker is NOT imported here — pytest-mock makes it available automatically as a fixture,
# just like capsys. You just add it as a function argument and pytest injects it for you.
from unittest.mock import MagicMock

import products


# --- view_products ---

def test_view_products_empty(mocker, capsys):
    # mocker is a pytest-mock fixture — it gives you a .patch() method to replace real functions with fakes
    # 'products.db.get_all_products' is the target: the db function as seen from inside products.py
    # return_value=[] makes the fake return an empty list whenever it is called
    mocker.patch('products.db.get_all_products', return_value=[])

    conn = MagicMock()           # fake db connection — needed by the function signature but never actually used
    products.view_products(conn) # call the real function — it will hit the mock and get [] back

    output = capsys.readouterr().out          # grab everything printed to stdout during this test
    assert "No products available." in output # confirm the empty-list message was printed


def test_view_products_shows_products(mocker, capsys):
    # make the fake db return a list of two products
    mocker.patch('products.db.get_all_products', return_value=[
        {"id": 1, "name": "coffee", "price": 3.50, "quantity": 10},
        {"id": 2, "name": "tea",    "price": 2.00, "quantity": 5}
    ])

    conn = MagicMock()           # fake connection
    products.view_products(conn) # call the real function with our fake product data

    output = capsys.readouterr().out               # capture printed output
    assert "coffee" in output                      # first product name should appear
    assert "3.50" in output                        # first product price should appear
    assert "tea" in output                         # second product name should appear
    assert "No products available." not in output  # empty message must NOT appear when products exist


# --- add_product ---

def test_add_product_empty_name(mocker, capsys):
    # simulate the user pressing Enter with nothing typed — input() returns "" which after .strip() is still ""
    mocker.patch('builtins.input', return_value="")

    # patch insert_product so we can later assert it was never reached
    # we save the return value as mock_insert so we can call .assert_not_called() on it
    mock_insert = mocker.patch('products.db.insert_product')

    conn = MagicMock()          # fake connection
    products.add_product(conn)  # call the real function — it should bail out early due to empty name

    output = capsys.readouterr().out                       # capture printed output
    assert "Product name cannot be empty." in output       # confirm the validation message was printed
    mock_insert.assert_not_called()                        # confirm we never reached the db insert — function returned early


def test_add_product_duplicate_name(mocker, capsys):
    # side_effect lets you give different return values per call — here input() is only called once (for the name)
    # the function returns early before asking for price or quantity
    mocker.patch('builtins.input', return_value="coffee")

    # fake db already has "coffee" in it — this simulates a duplicate
    mocker.patch('products.db.get_all_products', return_value=[
        {"id": 1, "name": "coffee", "price": 3.50, "quantity": 10}
    ])

    mock_insert = mocker.patch('products.db.insert_product')  # watch for unwanted insert calls

    conn = MagicMock()
    products.add_product(conn)

    output = capsys.readouterr().out
    assert "This product already exists." in output  # duplicate rejection message should be printed
    mock_insert.assert_not_called()                  # insert must never be called for a duplicate


def test_add_product_negative_price(mocker, capsys):
    # side_effect is a LIST — each call to input() consumes the next item in the list
    # call 1: product name
    # call 2: price "-1" → rejected (negative)
    # call 3: price "3.50" → accepted
    # call 4: quantity "10" → accepted
    mocker.patch('builtins.input', side_effect=["coffee", "-1", "3.50", "10"])
    mocker.patch('products.db.get_all_products', return_value=[])  # no duplicates
    mock_insert = mocker.patch('products.db.insert_product')

    conn = MagicMock()
    products.add_product(conn)

    output = capsys.readouterr().out
    assert "Product price cannot be less than 0." in output          # rejection message shown on first attempt
    mock_insert.assert_called_once_with(conn, "coffee", 3.50, 10)   # insert still happens after valid retry


def test_add_product_invalid_price(mocker, capsys):
    # call 1: name
    # call 2: "abc" → float("abc") raises ValueError, rejected
    # call 3: "3.50" → valid
    # call 4: quantity
    mocker.patch('builtins.input', side_effect=["coffee", "abc", "3.50", "10"])
    mocker.patch('products.db.get_all_products', return_value=[])
    mock_insert = mocker.patch('products.db.insert_product')

    conn = MagicMock()
    products.add_product(conn)

    output = capsys.readouterr().out
    assert "Invalid price." in output                              # non-numeric input triggers this message
    mock_insert.assert_called_once_with(conn, "coffee", 3.50, 10) # insert called after valid retry


def test_add_product_negative_quantity(mocker, capsys):
    # call 1: name
    # call 2: price (valid)
    # call 3: quantity "-5" → rejected (negative)
    # call 4: quantity "10" → accepted
    mocker.patch('builtins.input', side_effect=["coffee", "3.50", "-5", "10"])
    mocker.patch('products.db.get_all_products', return_value=[])
    mock_insert = mocker.patch('products.db.insert_product')

    conn = MagicMock()
    products.add_product(conn)

    output = capsys.readouterr().out
    assert "Quantity cannot be negative." in output                # rejection shown for negative quantity
    mock_insert.assert_called_once_with(conn, "coffee", 3.50, 10) # insert still fires after valid retry


def test_add_product_invalid_quantity(mocker, capsys):
    # call 1: name
    # call 2: price
    # call 3: "abc" → int("abc") raises ValueError, rejected
    # call 4: "10" → valid
    mocker.patch('builtins.input', side_effect=["coffee", "3.50", "abc", "10"])
    mocker.patch('products.db.get_all_products', return_value=[])
    mock_insert = mocker.patch('products.db.insert_product')

    conn = MagicMock()
    products.add_product(conn)

    output = capsys.readouterr().out
    assert "Invalid quantity." in output                           # non-integer quantity triggers this
    mock_insert.assert_called_once_with(conn, "coffee", 3.50, 10)


def test_add_product_success(mocker):
    # happy path — valid name, price, quantity, no duplicates
    # call 1: name, call 2: price, call 3: quantity
    mocker.patch('builtins.input', side_effect=["coffee", "3.50", "10"])
    mocker.patch('products.db.get_all_products', return_value=[])  # no existing products
    mock_insert = mocker.patch('products.db.insert_product')

    conn = MagicMock()
    products.add_product(conn)

    # assert_called_once_with checks: called exactly once AND with these exact arguments
    mock_insert.assert_called_once_with(conn, "coffee", 3.50, 10)


# --- get_new_name ---

def test_get_new_name_keep_current(mocker):
    # user says "n" → function should return the original name unchanged, no db call needed
    mocker.patch('builtins.input', return_value="n")

    conn = MagicMock()
    result = products.get_new_name(conn, "coffee", "1")  # pass current name and product id

    assert result == "coffee"  # original name returned as-is


def test_get_new_name_changed(mocker):
    # call 1: "y" — user wants to change the name
    # call 2: "latte" — the new name they type
    mocker.patch('builtins.input', side_effect=["y", "latte"])
    mocker.patch('products.db.get_all_products', return_value=[])  # no other products to conflict with

    conn = MagicMock()
    result = products.get_new_name(conn, "coffee", "1")

    assert result == "latte"  # new name should be returned


def test_get_new_name_duplicate_then_keep(mocker):
    # call 1: "y" — wants to change
    # call 2: "tea" — name is already taken by another product (id 2)
    # call 3: "n" — gives up and keeps the original name
    mocker.patch('builtins.input', side_effect=["y", "tea", "n"])

    # "tea" belongs to product id 2 — different from the product being edited (id 1)
    # so it counts as a duplicate
    mocker.patch('products.db.get_all_products', return_value=[
        {"id": 2, "name": "tea", "price": 2.00, "quantity": 5}
    ])

    conn = MagicMock()
    result = products.get_new_name(conn, "coffee", "1")

    assert result == "coffee"  # original name kept after duplicate rejection


def test_get_new_name_empty_then_valid(mocker):
    # edge case: user submits an empty name first, then provides a valid one
    # call 1: "y" — wants to change
    # call 2: "" — empty input, rejected; function loops back to outer while
    # call 3: "y" — tries again
    # call 4: "latte" — valid name this time
    mocker.patch('builtins.input', side_effect=["y", "", "y", "latte"])
    mocker.patch('products.db.get_all_products', return_value=[])

    conn = MagicMock()
    result = products.get_new_name(conn, "coffee", "1")

    assert result == "latte"  # valid name accepted on the second attempt


# --- get_new_price ---

def test_get_new_price_keep_current(mocker):
    # user says "n" — price stays the same, no input for a new value
    mocker.patch('builtins.input', return_value="n")

    result = products.get_new_price(3.50)  # get_new_price takes the current price, not a conn

    assert result == 3.50  # original price returned unchanged


def test_get_new_price_changed(mocker):
    # call 1: "y" — wants to change
    # call 2: "5.00" — new price
    mocker.patch('builtins.input', side_effect=["y", "5.00"])

    result = products.get_new_price(3.50)

    assert result == 5.00  # new price returned


def test_get_new_price_negative(mocker, capsys):
    # edge case: user enters a negative price — should be rejected and retried
    # call 1: "y" — wants to change
    # call 2: "-1" — rejected (negative)
    # call 3: "5.00" — accepted
    mocker.patch('builtins.input', side_effect=["y", "-1", "5.00"])

    result = products.get_new_price(3.50)

    output = capsys.readouterr().out
    assert "Price cannot be negative." in output  # rejection message shown
    assert result == 5.00                         # valid price accepted after retry


def test_get_new_price_invalid(mocker, capsys):
    # edge case: user types letters instead of a number
    # call 1: "y" — wants to change
    # call 2: "abc" — raises ValueError inside float(), rejected
    # call 3: "5.00" — accepted
    mocker.patch('builtins.input', side_effect=["y", "abc", "5.00"])

    result = products.get_new_price(3.50)

    output = capsys.readouterr().out
    assert "Invalid price." in output  # error shown for non-numeric input
    assert result == 5.00


# --- get_new_quantity ---

def test_get_new_quantity_keep_current(mocker):
    # user says "n" — quantity stays the same
    mocker.patch('builtins.input', return_value="n")

    result = products.get_new_quantity(10)

    assert result == 10  # original quantity returned unchanged


def test_get_new_quantity_changed(mocker):
    # call 1: "y" — wants to change
    # call 2: "20" — new quantity
    mocker.patch('builtins.input', side_effect=["y", "20"])

    result = products.get_new_quantity(10)

    assert result == 20  # new quantity returned


def test_get_new_quantity_negative(mocker, capsys):
    # edge case: user enters a negative quantity — rejected and retried
    # call 1: "y" — wants to change
    # call 2: "-5" — rejected
    # call 3: "20" — accepted
    mocker.patch('builtins.input', side_effect=["y", "-5", "20"])

    result = products.get_new_quantity(10)

    output = capsys.readouterr().out
    assert "Quantity cannot be negative." in output  # rejection message shown
    assert result == 20                              # valid quantity accepted after retry


def test_get_new_quantity_invalid(mocker, capsys):
    # edge case: user types a non-integer value
    # call 1: "y" — wants to change
    # call 2: "abc" — int("abc") raises ValueError, rejected
    # call 3: "20" — accepted
    mocker.patch('builtins.input', side_effect=["y", "abc", "20"])

    result = products.get_new_quantity(10)

    output = capsys.readouterr().out
    assert "Invalid quantity." in output  # error shown for non-integer input
    assert result == 20


# --- select_product ---
# NOTE: select_product calls view_products first (which calls db.get_all_products once),
# then calls db.get_all_products a second time for the matching loop.
# Using return_value means the same list is returned for both calls automatically.

def test_select_product_found(mocker):
    # mock both db calls — same return_value covers both the view and the lookup
    mocker.patch('products.db.get_all_products', return_value=[
        {"id": 1, "name": "coffee", "price": 3.50, "quantity": 10}
    ])
    mocker.patch('builtins.input', return_value="1")  # user types product id "1"

    conn = MagicMock()
    result = products.select_product(conn)

    # the product whose id matches "1" should be returned as a dict
    assert result == {"id": 1, "name": "coffee", "price": 3.50, "quantity": 10}


def test_select_product_not_found(mocker, capsys):
    # edge case: user types an id that doesn't exist in the list
    mocker.patch('products.db.get_all_products', return_value=[
        {"id": 1, "name": "coffee", "price": 3.50, "quantity": 10}
    ])
    mocker.patch('builtins.input', return_value="99")  # id 99 doesn't exist

    conn = MagicMock()
    result = products.select_product(conn)

    output = capsys.readouterr().out
    assert result is None                    # no match found, should return None
    assert "Product not found." in output    # inform the user nothing matched


# --- delete_product ---
# delete_product calls select_product internally, which uses one input() call for the id.
# Then delete_product uses a second input() call for the confirmation.
# So side_effect needs two values: [product_id, confirmation]

def test_delete_product_confirmed(mocker):
    # call 1 (inside select_product): product id
    # call 2 (inside delete_product): confirmation "y"
    mocker.patch('builtins.input', side_effect=["1", "y"])
    mocker.patch('products.db.get_all_products', return_value=[
        {"id": 1, "name": "coffee", "price": 3.50, "quantity": 10}
    ])
    mock_delete = mocker.patch('products.db.delete_product_in_db')  # watch for the delete call

    conn = MagicMock()
    products.delete_product(conn)

    # delete should have been called exactly once with the correct product id
    mock_delete.assert_called_once_with(conn, 1)


def test_delete_product_cancelled(mocker, capsys):
    # call 1: product id
    # call 2: "n" — user changes their mind
    mocker.patch('builtins.input', side_effect=["1", "n"])
    mocker.patch('products.db.get_all_products', return_value=[
        {"id": 1, "name": "coffee", "price": 3.50, "quantity": 10}
    ])
    mock_delete = mocker.patch('products.db.delete_product_in_db')

    conn = MagicMock()
    products.delete_product(conn)

    output = capsys.readouterr().out
    assert "Delete cancelled." in output  # cancellation message shown
    mock_delete.assert_not_called()       # delete must never be called when user says no


def test_delete_product_not_found(mocker):
    # edge case: user types an id that doesn't exist — select_product returns None,
    # so delete_product should return immediately without calling the db
    mocker.patch('builtins.input', return_value="99")  # id 99 not in the list
    mocker.patch('products.db.get_all_products', return_value=[
        {"id": 1, "name": "coffee", "price": 3.50, "quantity": 10}
    ])
    mock_delete = mocker.patch('products.db.delete_product_in_db')

    conn = MagicMock()
    products.delete_product(conn)

    mock_delete.assert_not_called()  # nothing to delete if product wasn't found
