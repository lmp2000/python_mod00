def ft_harvest_total():
    """Calculate and display the total harvest over 3 days."""
    day1 = int(input("Day 1 harvest: "))
    day2 = int(input("Day 2 harvest: "))
    day3 = int(input("Day 3 harvest: "))
    harvest = [day1, day2, day3]
    total = sum(harvest)
    print("Total harvest:", total)

# ft_harvest_total()
