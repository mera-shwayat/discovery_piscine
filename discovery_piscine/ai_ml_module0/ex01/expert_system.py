import sys
min_temp = 20
max_temp = 22
if len(sys.argv) == 3:
    try:
        min_temp = float(sys.argv[1])
        max_temp = float(sys.argv[2])
    except ValueError:
        print("min and max must be number")
        sys.exit(1)
indoor = None
try:
    for line in sys.stdin:
        try:
            outside  = float(line)
        except ValueError:
            continue
        if indoor is None:
            indoor = outside
        if indoor < min_temp:
            action = "heating"
            indoor += 0.5
        elif indoor > max_temp:
            action = "cooling"
            indoor -= 0.5
        else:
            action = "nothing"
            indoor += (outside - indoor) * 0.05
        print(f"{outside} - {action} - {indoor:.2f}",flush=True)
except KeyboardInterrupt:
    sys.exit(0)