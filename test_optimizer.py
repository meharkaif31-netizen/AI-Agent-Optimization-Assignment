from src.optimizer import optimize_context


def test_optimizer():

    result = optimize_context("  AI Agent  ")

    assert result == "AI Agent"