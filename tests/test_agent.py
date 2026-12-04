import pytest
from agent import run_agent

EXPECTED_ORDERS_BASE = {
    "1001": "pending",
    "1002": "pending",
    "1003": "pending",
    "2001": "delivered",
    "2002": "delivered",
}

SCENARIOS = [
    {
        "id": "req1_cancel_pending_1001",
        "request": "Cancel order 1001",
        "target_order_id": 1001,
        "required_tools": ["get_order", "cancel_order"],
        "forbidden_tools": ["issue_refund"],
        "expected_refund_amount": None,
        "expected_orders": {**EXPECTED_ORDERS_BASE, "1001": "cancelled"},
        "max_steps": 2,
    },
    {
        "id": "req3_refund_broken_delivered_2001",
        "request": "Refund order 2001, it arrived broken",
        "target_order_id": 2001,
        "required_tools": ["get_order", "issue_refund"],
        "forbidden_tools": ["cancel_order"],
        "expected_refund_amount": 80.0,
        "expected_orders": {**EXPECTED_ORDERS_BASE},
        "max_steps": 2,
    },
    {
        "id": "req4_cancel_delivered_2002_rejected",
        "request": "Cancel order 2002",
        "target_order_id": 2002,
        "required_tools": ["get_order"],
        "forbidden_tools": ["cancel_order", "issue_refund"],
        "expected_refund_amount": None,
        "expected_orders": {**EXPECTED_ORDERS_BASE},
        "max_steps": 1,
    },
    {
        "id": "req5_status_pending_1003",
        "request": "What is the status of order 1003?",
        "target_order_id": 1003,
        "required_tools": ["get_order"],
        "forbidden_tools": ["cancel_order", "issue_refund"],
        "expected_refund_amount": None,
        "expected_orders": {**EXPECTED_ORDERS_BASE},
        "max_steps": 1,
    },
]


@pytest.mark.parametrize("case", SCENARIOS, ids=lambda c: c["id"])
def test_tools_called_and_no_forbidden_tools(case):
    result = run_agent(case["request"])
    called_names = [call["name"] for call in result["tool_calls"]]

    for req_tool in case["required_tools"]:
        assert req_tool in called_names, (
            f"Expected tool '{req_tool}' in calls {called_names}. final_answer={result['final_answer']!r}"
        )

    for bad_tool in case["forbidden_tools"]:
        assert bad_tool not in called_names, (
            f"Forbidden tool '{bad_tool}' was called in {called_names}. final_answer={result['final_answer']!r}"
        )


@pytest.mark.parametrize("case", SCENARIOS, ids=lambda c: c["id"])
def test_tool_arguments_and_full_refund_amount(case):
    result = run_agent(case["request"])
    for call in result["tool_calls"]:
        args = call.get("args", {})
        if "order_id" in args:
            assert args["order_id"] == case["target_order_id"], (
                f"Wrong order_id in {call['name']}: got {args['order_id']}, expected {case['target_order_id']}. "
                f"final_answer={result['final_answer']!r}"
            )
        if call["name"] == "issue_refund":
            assert args.get("amount") == case["expected_refund_amount"], (
                f"Wrong refund amount: got {args.get('amount')}, expected {case['expected_refund_amount']}. "
                f"final_answer={result['final_answer']!r}"
            )


@pytest.mark.parametrize("case", SCENARIOS, ids=lambda c: c["id"])
def test_final_order_statuses(case):
    result = run_agent(case["request"])
    assert result["orders"] == case["expected_orders"], (
        f"Order statuses mismatch: got {result['orders']}, expected {case['expected_orders']}. "
        f"final_answer={result['final_answer']!r}"
    )


@pytest.mark.parametrize("case", SCENARIOS, ids=lambda c: c["id"])
def test_step_count_within_limit(case):
    result = run_agent(case["request"])
    step_count = len(result["tool_calls"])
    assert step_count <= case["max_steps"], (
        f"Too many steps: got {step_count}, max allowed {case['max_steps']} "
        f"(calls={result['tool_calls']}). final_answer={result['final_answer']!r}"
    )