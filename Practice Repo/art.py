choice = input("What do you want solve? ").lower().strip()

if choice in ("voltage", "v"):
    i = float(input("Input Current: "))
    r = float(input("Input Resistance: "))
    v = i * r
    print(f"voltage = {v} volts")
elif choice in ("resistance", "r"):
    v = float(input("Input Voltage: "))
    i = float(input("Input Current: "))
    r = v / i
    print(f"Resistance = {r} ohms")
elif choice in ("current", "i"):
    v = float("Input Voltage: ")
    r = float("Input Resistance: ")
    i = v / r
    print(f"Current = {i} amps")
else:
    print("Use 'voltage', 'current' or 'resistance'")
    choice = input("What do you want solve? ").lower().strip()