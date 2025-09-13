import json
import random
import string
from datetime import datetime
from typing import Any, Dict

def generate_random_string(length=8):
    return ''.join(random.choices(string.ascii_letters + string.digits, k=length))

def generate_test_email():
    return f"test_{generate_random_string(6)}@example.com"

def load_json_file(file_path):
    with open(file_path, 'r') as file:
        return json.load(file)

def save_json_file(data, file_path):
    with open(file_path, 'w') as file:
        json.dump(data, file, indent=2)

def deep_compare_dicts(dict1, dict2):
    """Recursively compare two dictionaries"""
    if isinstance(dict1, dict) and isinstance(dict2, dict):
        if set(dict1.keys()) != set(dict2.keys()):
            return False
        return all(deep_compare_dicts(dict1[k], dict2[k]) for k in dict1.keys())
    elif isinstance(dict1, list) and isinstance(dict2, list):
        if len(dict1) != len(dict2):
            return False
        return all(deep_compare_dicts(d1, d2) for d1, d2 in zip(dict1, dict2))
    else:
        return dict1 == dict2