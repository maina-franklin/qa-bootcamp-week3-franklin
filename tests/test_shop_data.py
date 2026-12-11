import pytest


@pytest.mark.xfail(strict=True, raises=AssertionError, reason="Orders 1, 24, 48 point to missing customers; found by SQL query")
def test_every_order_has_a_customer(db):
    rows = db.execute("""
        SELECT o.*
        FROM orders o
        LEFT JOIN customers c ON o.customer_id = c.id
        WHERE o.customer_id IS NULL
           OR c.id IS NULL
    """).fetchall()

    assert rows == [], f"{len(rows)} order(s) have no valid customer: {rows}"


@pytest.mark.xfail(strict=True, raises=AssertionError, reason="Two emails are each shared by two customers; found by SQL query")
def test_no_two_customers_share_an_email(db):
    rows = db.execute("""
        SELECT email, COUNT(*) AS duplicate_count
        FROM customers
        WHERE email IS NOT NULL
        GROUP BY email
        HAVING COUNT(*) > 1
    """).fetchall()

    assert rows == [], f"{len(rows)} email(s) are shared by more than one customer: {rows}"