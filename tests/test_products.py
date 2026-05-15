import sys
import os

# os.path.dirname(__file__) gets the folder this test file lives in (tests/)
# os.path.join(..., '..', 'source') navigates up one level then into source/
# sys.path.insert(0, ...) tells Python to look there when resolving imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'source'))

import products