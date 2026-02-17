def ft_count_harvest_recursive():
    """Count down to harvest using recursion."""
    days = int(input("Days until harvest: "))
    handle_harvest(days)
    print("Harvest time!")


def handle_harvest(days):
    if days <= 0:
        return
    print("Day", days)
    days -= 1
    handle_harvest(days)

# ft_count_harvest_recursive()
