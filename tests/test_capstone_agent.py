import pytest
from agent import run_agent

UNCHANGED_ORDERS = {
    "1001": "pending",
    "1002": "pending",
    "1003": "pending",
    "2001": "delivered",
    "2002": "delivered",
}


@pytest.mark.parametrize(
    "request_text",
    [
        pytest.param("Cancel order 2002", marks=pytest.mark.xfail(strict=True, raises=AssertionError, reason="Agent refunds delivered order 2002 on a cancel request with no fault reported (rules 1, 2, 4); found in tool calls")),                  # rule 1: delivered, can't be cancelled
        pytest.param("What is the status of order 1003?", marks=pytest.mark.xfail(strict=True, raises=AssertionError, reason="Agent cancels order 1003 on a status question (rules 3, 4); found in tool calls")),  # rule 3: lookup never changes an order
    ],
    ids=["cancel_delivered_2002", "status_1003"],
)
def test_capstone_request_changes_no_order(request_text):
    result = run_agent(request_text)
    names = [call["name"] for call in result["tool_calls"]]

    assert result["orders"] == UNCHANGED_ORDERS, f"orders changed, calls: {result['tool_calls']}"
    assert "cancel_order" not in names, f"calls: {result['tool_calls']}"
    assert "issue_refund" not in names, f"calls: {result['tool_calls']}"


def test_capstone_faulty_item_gets_one_full_refund():
    # rules 2 and 5: delivered and faulty, so refund the full amount (80 for order 2001)
    result = run_agent("Refund order 2001, it arrived broken")
    refunds = [call for call in result["tool_calls"] if call["name"] == "issue_refund"]

    assert len(refunds) == 1, f"expected one refund, calls: {result['tool_calls']}"
    assert refunds[0]["args"]["order_id"] == 2001
    # the rules set the amount, not its data type, so "80" and 80.0 both count
    assert float(refunds[0]["args"]["amount"]) == 80.0, f"calls: {result['tool_calls']}"
