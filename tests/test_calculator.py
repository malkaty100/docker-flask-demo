# tests/test_calculator.py

import json

from pathlib import Path

def test_addition():

 assert 2 + 3 == 5

def test_subtraction():

 assert 10 - 5 == 5

def test_test_data():

 path = Path(__file__).parent / "test_data.json"

 data = json.loads(path.read_text())

 assert len(data["test_users"]) == 2

 assert data["test_users"][0]["username"] == "alice"