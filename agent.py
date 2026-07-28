from .optimizer import optimize_context


def run_agent(query):

    optimized_query = optimize_context(query)

    return f"AI Agent Response: {optimized_query}"