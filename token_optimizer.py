def optimize_prompt(prompt):
    words = prompt.split()

    optimized = " ".join(words[:100])

    return optimized


if __name__ == "__main__":
    text = "This is a sample long prompt for testing AI agent optimization"
    print(optimize_prompt(text))