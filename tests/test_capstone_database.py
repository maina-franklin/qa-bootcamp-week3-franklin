import pytest


@pytest.mark.xfail(strict=True, raises=AssertionError, reason="Order items 77, 110, 130, 135 have quantity below 1; found by SQL query")
def test_capstone_item_quantity_is_at_least_one(db):
    # Source: data integrity rule 3
    rows = db.execute("""
        SELECT *
        FROM order_items
        WHERE quantity IS NULL
           OR quantity < 1
    """).fetchall()

    assert rows == [], f"{len(rows)} item(s) have an invalid quantity: {rows}"


@pytest.mark.xfail(strict=True, raises=AssertionError, reason="Order 57 total is 477.9 but items sum to 467.9; found by SQL query")
def test_capstone_order_total_matches_items(db):
    # Source: my integrity rule, total = sum of quantity * unit_price
    # LEFT JOIN keeps orders with no items. Values are compared in whole cents.
    rows = db.execute("""
        SELECT o.id,
               o.total,
               ROUND(COALESCE(SUM(oi.quantity * oi.unit_price), 0), 2) AS items_total
        FROM orders o
        LEFT JOIN order_items oi ON o.id = oi.order_id
        GROUP BY o.id, o.total
        HAVING o.total IS NULL
            OR ROUND(o.total * 100)
               <> ROUND(COALESCE(SUM(oi.quantity * oi.unit_price), 0) * 100)
    """).fetchall()

    assert rows == [], f"{len(rows)} order total(s) do not match (id, total, items): {rows}"
