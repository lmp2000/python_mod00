def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    seed_type = seed_type.capitalize()
    if unit == "packets":
        expression = f"{quantity} packets available"
    elif unit == "grams":
        expression = f"{quantity} grams total"
    elif unit == "area":
        expression = f"covers {quantity} square meters"
    else:
        expression = "Unknown unit type"
    print(f"{seed_type} seeds: {expression}")

# ft_seed_inventory("lettuce", 12, "area")
