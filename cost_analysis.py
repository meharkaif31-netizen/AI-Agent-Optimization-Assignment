def calculate_reduction(before, after):

    reduction = ((before - after) / before) * 100

    return reduction


before_tokens = 10000
after_tokens = 3500

print(
    "Token Reduction:",
    calculate_reduction(before_tokens, after_tokens),
    "%"
)