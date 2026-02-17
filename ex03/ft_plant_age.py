def ft_plant_age():
    """Check if a plant is ready for harvest based on its age."""
    plant_age = int(input("Enter plant age in days: "))
    if plant_age > 60:
        print("Plant is ready to harvest!")
    else:
        print("Plant needs more time to grow.")

# ft_plant_age()
