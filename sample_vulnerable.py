"""
Sample file with intentional issues for analyzer demonstration.
DO NOT use this in production.
"""

import pickle
import subprocess
import hashlib
import sqlite3
import yaml

# ❌ Hardcoded credentials (SEC-001)
password = "super_secret_123"
api_key  = "sk-prod-abcdefghijklmnop"

def authenticate(username, user_password):
    # ❌ Hardcoded DB password
    db_password = "dbpass123"
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    # ❌ SQL Injection via f-string (SEC-002)
    cursor.execute(f"SELECT * FROM users WHERE name = '{username}'")

    # ❌ Division by zero possible when result is empty
    row_count = cursor.fetchall()
    avg = 100 / len(row_count)

    return cursor.fetchone()


def load_user_data(filename):
    # ❌ Insecure deserialization (SEC-004)
    with open(filename, 'rb') as f:
        data = pickle.loads(f.read())
    return data


def run_command(user_input):
    # ❌ Shell injection via shell=True (SEC-003)
    result = subprocess.run(user_input, shell=True, capture_output=True)
    return result.stdout


def hash_password(pw):
    # ❌ Weak hash algorithm (SEC-006)
    return hashlib.md5(pw.encode()).hexdigest()


def process_config(config_str):
    # ❌ Unsafe YAML load (SEC-005)
    return yaml.load(config_str)


def deeply_nested_function(items, threshold, multiplier, offset, debug, verbose, log_level):
    # ❌ Too many parameters (STY-001)
    # ❌ High nesting depth
    result = []
    for item in items:
        if item > threshold:
            if item * multiplier > 100:
                if offset > 0:
                    if debug:
                        if verbose:
                            print(f"Processing {item}")  # ❌ print statement
                            result.append(item * multiplier + offset)
    return result


def calculate_stats(data):
    # ❌ Unreachable code after return (BUG-004)
    if not data:
        return None
        print("This is unreachable!")  # dead code

    total = sum(data)
    # ❌ Potential infinite loop (BUG-002)
    i = 0
    while True:
        if i >= len(data):
            break
        i += 1

    return total / len(data)


# ❌ Mutable default argument (syntax warning)
def append_item(value, items=[]):
    items.append(value)
    return items


# ❌ Variable assigned but never used (DFA-001)
unused_constant = 42
debug_flag = True   # ❌ DEBUG mode

# ❌ Using == None instead of is None
def check_value(x):
    if x == None:
        return "null"
    if x == True:
        return "yes"
    return "other"


class DataProcessor:
    # ❌ Missing docstring (STY-003)

    def process(self, raw_input):
        # ❌ exec() usage (SEC-002)
        exec(raw_input)

    def duplicate_logic(self, data):
        # ❌ Duplicate code block
        result = []
        for item in data:
            if item > 0:
                result.append(item * 2)
        return result

    def duplicate_logic_2(self, data):
        # Identical to above — duplication detected
        result = []
        for item in data:
            if item > 0:
                result.append(item * 2)
        return result
