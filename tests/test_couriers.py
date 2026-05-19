import sys
import os

# os.path.dirname(__file__) gets the folder this test file lives in (tests/)
# os.path.join(..., '..', 'source') navigates up one level then into source/
# sys.path.insert(0, ...) tells Python to look there when resolving imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'source'))

import couriers


def test_next_id_empty_list():
    # when there are no couriers, the first id should be 1
    assert couriers.next_id([]) == 1


def test_next_id_returns_max_plus_one():
    # should return one higher than the highest existing id
    items = [{"id": 1}, {"id": 3}, {"id": 2}]
    assert couriers.next_id(items) == 4
    
