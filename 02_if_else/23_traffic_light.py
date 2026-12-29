"""What to do at each traffic light."""

for light in ("red", "yellow", "green", "blue"):
    if light == "red":
        action = "stop"
    elif light == "yellow":
        action = "slow down"
    elif light == "green":
        action = "go"
    else:
        action = "treat the signal as broken"
    print(f"{light}: {action}")
