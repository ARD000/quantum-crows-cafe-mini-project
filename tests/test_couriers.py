import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'source'))

from unittest.mock import MagicMock
import couriers


import sys
import os
 
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'source'))
 
from unittest.mock import MagicMock
import couriers
 
FAKE_COURIERS = [
    {"id": 1, "name": "Alice", "phone": "07000111222"},
    {"id": 2, "name": "Bob",   "phone": "07999888777"},
]
 
# --- view_couriers ---
 
def test_view_couriers_empty(mocker, capsys):
    mocker.patch('couriers.db.get_all_couriers', return_value=[])
    conn = MagicMock()
    couriers.view_couriers(conn)
    output = capsys.readouterr().out
    assert "No couriers available!" in output
 
def test_view_couriers_shows_couriers(mocker, capsys):
    mocker.patch('couriers.db.get_all_couriers', return_value=FAKE_COURIERS)
    conn = MagicMock()
    couriers.view_couriers(conn)
    output = capsys.readouterr().out
    assert "Alice" in output
    assert "07000111222" in output
    assert "Bob" in output
    assert "No couriers available!" not in output
 
 
# --- add_couriers ---
 
def test_add_couriers_duplicate(mocker, capsys):
    mocker.patch('builtins.input', side_effect=["Alice", "07000111222"])
    mocker.patch('couriers.db.get_all_couriers', return_value=FAKE_COURIERS)
    mock_insert = mocker.patch('couriers.db.insert_courier')
    conn = MagicMock()
    couriers.add_couriers(conn)
    output = capsys.readouterr().out
    assert "This courier already exists!" in output
    mock_insert.assert_not_called()
 
 
def test_add_couriers_success(mocker):
    mocker.patch('builtins.input', side_effect=["Charlie", "07111222333"])
    mocker.patch('couriers.db.get_all_couriers', return_value=FAKE_COURIERS)
    mock_insert = mocker.patch('couriers.db.insert_courier')
    conn = MagicMock()
    couriers.add_couriers(conn)
    mock_insert.assert_called_once_with(conn, "Charlie", "07111222333")
 
 
# --- select_courier ---
 
def test_select_courier_found(mocker):
    mocker.patch('couriers.db.get_all_couriers', return_value=FAKE_COURIERS)
    mocker.patch('builtins.input', return_value="1")
    conn = MagicMock()
    result = couriers.select_courier(conn)
    assert result == {"id": 1, "name": "Alice", "phone": "07000111222"}
 
 
def test_select_courier_not_found(mocker, capsys):
    mocker.patch('couriers.db.get_all_couriers', return_value=FAKE_COURIERS)
    mocker.patch('builtins.input', return_value="99")
    conn = MagicMock()
    result = couriers.select_courier(conn)
    output = capsys.readouterr().out
    assert result is None
    assert "Courier not found." in output
 
 
# --- delete_courier ---
 
def test_delete_courier_confirmed(mocker):
    mocker.patch('couriers.db.get_all_couriers', return_value=FAKE_COURIERS)
    mocker.patch('builtins.input', side_effect=["1", "y"])
    mock_delete = mocker.patch('couriers.db.delete_courier_in_db')
    conn = MagicMock()
    couriers.delete_courier(conn)
    mock_delete.assert_called_once_with(conn, 1)
 
 
def test_delete_courier_cancelled(mocker, capsys):
    mocker.patch('couriers.db.get_all_couriers', return_value=FAKE_COURIERS)
    mocker.patch('builtins.input', side_effect=["1", "n"])
    mock_delete = mocker.patch('couriers.db.delete_courier_in_db')
    conn = MagicMock()
    couriers.delete_courier(conn)
    output = capsys.readouterr().out
    assert "Delete cancelled." in output
    mock_delete.assert_not_called()
 
 
def test_delete_courier_not_found(mocker):
    mocker.patch('couriers.db.get_all_couriers', return_value=FAKE_COURIERS)
    mocker.patch('builtins.input', return_value="99")
    mock_delete = mocker.patch('couriers.db.delete_courier_in_db')
    conn = MagicMock()
    couriers.delete_courier(conn)
    mock_delete.assert_not_called()
 
 
# --- get_new_courier_name ---
 
def test_get_new_courier_name_keep_current(mocker):
    mocker.patch('builtins.input', return_value="n")
    conn = MagicMock()
    result = couriers.get_new_courier_name(conn, "Alice", "1")
    assert result == "Alice"
 
 
def test_get_new_courier_name_changed(mocker):
    mocker.patch('builtins.input', side_effect=["y", "Charlie"])
    mocker.patch('couriers.db.get_all_couriers', return_value=FAKE_COURIERS)
    conn = MagicMock()
    result = couriers.get_new_courier_name(conn, "Alice", "1")
    assert result == "charlie"
 
 
def test_get_new_courier_name_duplicate_then_keep(mocker):
    # "Bob" is already taken by courier id 2, so user gives up and keeps "Alice"
    mocker.patch('builtins.input', side_effect=["y", "Bob", "n"])
    mocker.patch('couriers.db.get_all_couriers', return_value=FAKE_COURIERS)
    conn = MagicMock()
    result = couriers.get_new_courier_name(conn, "Alice", "1")
    assert result == "Alice"
 
 
# --- get_new_courier_phone ---
 
def test_get_new_courier_phone_keep_current(mocker):
    mocker.patch('builtins.input', return_value="n")
    conn = MagicMock()
    result = couriers.get_new_courier_phone(conn, "07000111222", "1")
    assert result == "07000111222"
 
 
def test_get_new_courier_phone_changed(mocker):
    mocker.patch('builtins.input', side_effect=["y", "07111222333"])
    mocker.patch('couriers.db.get_all_couriers', return_value=FAKE_COURIERS)
    conn = MagicMock()
    result = couriers.get_new_courier_phone(conn, "07000111222", "1")
    assert result == "07111222333"
 
 
# from operator import add
# import sys
# import os
 
# # os.path.dirname(__file__) gets the folder this test file lives in (tests/)
# # os.path.join(..., '..', 'source') navigates up one level then into source/
# # sys.path.insert(0, ...) tells Python to look there when resolving imports
# sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'source'))
 
# # MagicMock: a fake object we can pass in place of a real db connection
# # mocker is NOT imported here — pytest-mock makes it available automatically as a fixture,
# # just like capsys. You just add it as a function argument and pytest injects it for you.
# from unittest.mock import MagicMock
 
# import couriers
 
 
# def test_next_id_empty_list():
#     # when there are no couriers, the first id should be 1
#     assert couriers.next_id([]) == 1
 
 
# def test_next_id_returns_max_plus_one():
#     # should return one higher than the highest existing id
#     items = [{"id": 1}, {"id": 3}, {"id": 2}]
#     assert couriers.next_id(items) == 4
   
# def test_view_couriers_empty(mocker, capsys):
#     # mocker is a pytest-mock fixture — it gives you a .patch() method to replace real functions with fakes
#     # 'couriers.db.get_all_couriers' is the target: the db function as seen from inside couriers.py
#     # return_value=[] makes the fake return an empty list whenever it is called
#     mocker.patch('couriers.db.get_all_couriers', return_value=[])
 
#     conn = MagicMock()           # fake db connection — needed by the function signature but never actually used
#     couriers.view_couriers(conn) # call the real function — it will hit the mock and get [] back
 
#     output = capsys.readouterr().out          # grab everything printed to stdout during this test
#     assert "No couriers available!" in output # confirm the empty-list message was printed
 
# def test_view_couriers_shows_couriers(mocker, capsys):
#     # make the fake db return a list of two couriers
#     mocker.patch('couriers.db.get_all_couriers', return_value=[
#         {"id": 1, "name": "Alice", "phone": "122323321"},
#         {"id": 2, "name": "Bob",   "phone": "123456789"}
#     ])
 
#     conn = MagicMock()           # fake connection
#     couriers.view_couriers(conn) # call the real function with our fake courier data
 
#     output = capsys.readouterr().out               # capture printed output
#     assert "ID: 1" in output                       # first courier id should appear
#     assert "Alice" in output                       # first courier name should appear
#     assert "123456789" in output                   # second courier phone should appear
#     assert "No couriers available!" not in output  # empty message must NOT appear when couriers exist
 
# #----- add couriers -----
 
# def test_add_courier_empty_name(mocker, capsys):
#     # simulate the user pressing Enter with nothing typed — input() returns "" which after .strip() is still ""
#     mocker.patch('builtins.input', return_value="")
 
#     # patch insert_courier so we can later assert it was never reached
#     # we save the return value as mock_insert so we can call .assert_not_called() on it
#     mock_insert = mocker.patch('couriers.db.insert_courier')
 
#     conn = MagicMock()          # fake connection
#     couriers.add_couriers(conn)  # call the real function — it should bail out early due to empty name
 
#     output = capsys.readouterr().out                       # capture printed output
#     assert "Courier name cannot be empty!\n" in output       # confirm the validation message was printed
#     mock_insert.assert_not_called()                        # confirm we never reached the db insert — function returned early
 
 
# ## ---
 
# def test_add_courier_duplicate_name(mocker, capsys):
#     # side_effect lets you give different return values per call — here input() is only called once (for the name)
#     # the function returns early before asking for price or quantity
#     mocker.patch('builtins.input', return_value="jim")
 
#     # fake db already has "jim" in it — this simulates a duplicate
#     mocker.patch('couriers.db.get_all_couriers', return_value=[
#         {"id": 1, "name": "jim", "phone": "123456789"}
#     ])
 
#     mock_insert = mocker.patch('couriers.db.insert_courier')  # watch for unwanted insert calls
 
#     conn = MagicMock()
#     couriers.add_couriers(conn)
 
#     output = capsys.readouterr().out
#     assert "This courier already exists." in output  # duplicate rejection message should be printed
#     mock_insert.assert_not_called()                  # insert must never be called for a duplicate