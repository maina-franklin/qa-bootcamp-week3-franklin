# QA Bootcamp: Week 3 starter

This is your starting point for Week 3. Create your own copy with **Use this template**, then clone your copy.

## What's in here

| Folder | What it's for |
|---|---|
| `data/` | `shop.db`, a SQLite database for an online hardware shop (customers, products, orders, order_items). |
| `sql/` | Your SQL queries go here. |
| `python_basics/` | Your Python practice scripts go here. |
| `src/` | Code you will test: `chatbot/` (a returns-policy chatbot) and `agent/` (a customer-support agent). Treat both as black boxes: test them through their functions and don't read their code. |
| `tests/` | Your pytest tests. `test_setup.py` checks your environment is ready. |

## You need

Python 3.9 or newer. Check with `python3 --version` (on Windows: `python --version`).

## Set up

Create a virtual environment in the project folder:

```bash
python3 -m venv venv
```

Activate it.

Mac or Linux:

```bash
source venv/bin/activate
```

Windows:

```
venv\Scripts\activate
```

Install the packages:

```bash
pip install -r requirements.txt
```

## Run the tests

```bash
pytest
```

You should see `1 passed`. Because `pytest.ini` puts `src` on the path, your tests can import the code directly:

```python
from chatbot import ask, all_answers
from agent import run_agent
```
## Day 12: SQL data quality and Python basics

| Path | What it does | How to run |
|---|---|---|
| `sql/data-quality.sql` | Five queries that find rows breaking data rules in `data/shop.db`: orders with a missing customer, duplicate customer emails, order items with quantity below 1, products with negative stock, and orders with no items. A query that returns rows means the rule is broken. Also includes a stretch query comparing each order's total with the sum of its items. | Open `data/shop.db` in DBeaver, then run each query |
| `python_basics/dictionaries.py` | Practice with Python dictionaries, including `.get()` for safe lookups | `python python_basics/dictionaries.py` |
| `python_basics/functions.py` | Practice with defining and calling functions | `python python_basics/functions.py` |
| `python_basics/conditionals.py` | Practice with `if`, `elif`, `else` and checking for `None` | `python python_basics/conditionals.py` |
| `src/profile_validator.py` | Python port of my TypeScript validator. `is_notified(user)` returns the `notifications` value, or `False` when `settings` or `notifications` is missing, without errors | `python src/profile_validator.py` |

## Running tests

- `pytest` runs the regression tests in `tests/`.
- `pytest experiments/` runs today's experiments.

## Day 13: Automated tests

Run all tests from the project root (the folder containing `data/` and `tests/`):

```bash
pytest
```

Run a single file, for example the data tests:

```bash
pytest tests/test_shop_data.py -v
```

| Test file | What it covers |
|---|---|
| `tests/conftest.py` | Shared fixtures: `cart` creates and deletes a cart through the API, and `db` opens `data/shop.db` read-only and closes it afterwards |
| `tests/test_setup.py` | Checks the environment is ready (Python 3.9 or newer) |
| `tests/test_pytest_basics.py` | Practice tests for pytest basics: asserts, parametrize and expected exceptions |
| `tests/test_profile_validator.py` | Tests `is_notified(user)`, including users with missing `settings` or `notifications` |
| `tests/test_api.py` | Checks the products API returns 200, a positive total, and a first product with a name and price |
| `tests/test_cart.py` | Adds a product to a cart and reads it back; also a test that a missing quantity is rejected, marked xfail because the API returns 404 instead of 422 |
| `tests/test_shop_data.py` | Runs the first two data-quality rules from `sql/data-quality.sql` and asserts that no rows break them |

### Tests that fail on purpose

Two tests in `tests/test_shop_data.py` are expected to fail, because `data/shop.db` really contains rows that break the rules:

- `test_every_order_has_a_customer`: 3 orders (ids 1, 24 and 48) point to customer ids 9003, 9002 and 9001, which do not exist.
- `test_no_two_customers_share_an_email`: 2 emails are each used by 2 different customers.

A full run should end with `2 failed, 18 passed, 1 xfailed`.
