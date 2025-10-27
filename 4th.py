def monkey_and_banana():
    # Possible states: (Monkey_Position, Box_Position, Has_Banana)
    states = [("floor", "corner", False)]

    print("Initial state:", states[0])

    # Step 1: Monkey moves box under bananas
    states.append(("floor", "center", False))
    print("Monkey pushes box to center.")

    # Step 2: Monkey climbs on box
    states.append(("box", "center", False))
    print("Monkey climbs on box.")

    # Step 3: Monkey grabs banana
    states.append(("box", "center", True))
    print("Monkey grabs the banana!")

    print("\nFinal state:", states[-1])

monkey_and_banana()
