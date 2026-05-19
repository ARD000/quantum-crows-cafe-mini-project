import sys
import os

# navigate from tests/ up one level then into source/ so we can import db
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'source'))

# MagicMock lets us build a fake psycopg2 connection without a real database
# mocker is injected by pytest-mock automatically — no import needed for that
from unittest.mock import MagicMock

import db


# --- How the cursor mock works ---
# db.py opens cursors like this:
#
#   with conn.cursor() as cur:
#       cur.execute(...)
#
# that "with ... as cur" is a context manager — it needs manual setup with MagicMock
# because "cur" isn't directly what conn.cursor() returns, it's what __enter__() returns
# so i have to reach all the way down the chain to get the right object:
#
#   mock_conn.cursor.return_value            → what cursor() returns when called
#   mock_conn.cursor.return_value.__enter__  → the __enter__ method on that object
#   ....__enter__.return_value               → what __enter__() returns — this is "cur"
#
# i set it up like this so both this test and db.py are pointing at the same mock object:
#   mock_cursor = mock_conn.cursor.return_value.__enter__.return_value
#
# once that's done, mock_cursor behaves like a real cursor — i can set fetchall.return_value
# on it and assert what execute() was called with


# --- get_all_products ---

def test_get_all_products_returns_correct_dicts():
    mock_conn = MagicMock()  # fake psycopg2 connection — no real DB needed

    # wire up the context manager so "with conn.cursor() as cur" gives us mock_cursor
    mock_cursor = mock_conn.cursor.return_value.__enter__.return_value

    # simulate what postgres would send back — a list of raw tuples, one per row
    # (matching the column order: product_id, name, price, quantity)
    mock_cursor.fetchall.return_value = [
        (1, "coffee", 3.50, 10),
        (2, "tea",    2.00, 5)
    ]

    result = db.get_all_products(mock_conn)  # call the real function with our fake connection

    # verify the exact SQL string that was passed to execute()
    # if someone changes the query in db.py this test will catch it
    mock_cursor.execute.assert_called_once_with(
        "SELECT product_id, name, price, quantity FROM products"
    )

    # verify the raw tuples were correctly mapped to dicts with the right keys
    assert result == [
        {"id": 1, "name": "coffee", "price": 3.50, "quantity": 10},
        {"id": 2, "name": "tea",    "price": 2.00, "quantity": 5}
    ]


def test_get_all_products_returns_empty_list_on_no_rows():
    # edge case: table is empty — fetchall returns [] and the function should return []
    mock_conn = MagicMock()
    mock_cursor = mock_conn.cursor.return_value.__enter__.return_value
    mock_cursor.fetchall.return_value = []  # simulate an empty table

    result = db.get_all_products(mock_conn)

    assert result == []  # empty list expected, not None or an error


# --- insert_product ---

def test_insert_product_executes_correct_sql():
    mock_conn = MagicMock()
    mock_cursor = mock_conn.cursor.return_value.__enter__.return_value

    db.insert_product(mock_conn, "coffee", 3.50, 10)  # call with real args

    # verify the INSERT query and the exact values passed as parameters
    # %s placeholders are filled by psycopg2 — we check the tuple of values separately
    mock_cursor.execute.assert_called_once_with(
        "INSERT INTO products (name, price, quantity) VALUES (%s, %s, %s)",
        ("coffee", 3.50, 10)
    )

    # verify commit() was called — without this the insert would never be saved to the DB
    mock_conn.commit.assert_called_once()


def test_insert_product_commits_transaction():
    # separate focused test: even if we don't care about the SQL, commit must always happen
    mock_conn = MagicMock()

    db.insert_product(mock_conn, "latte", 4.00, 20)

    # if commit is missing from db.py this test fails — important safety net
    mock_conn.commit.assert_called_once()
