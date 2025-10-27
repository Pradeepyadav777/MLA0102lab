def hanoi(n, source, helper, target):
    if n == 1:
        print(f"Move disk 1 from {source} → {target}")
        return
    hanoi(n - 1, source, target, helper)
    print(f"Move disk {n} from {source} → {target}")
    hanoi(n - 1, helper, source, target)

# Example: Move 3 disks from A to C using B
n = 3
hanoi(n, 'A', 'B', 'C')
