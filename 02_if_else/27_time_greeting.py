"""Greet according to the current hour."""

from datetime import datetime

hour = datetime.now().hour

if 5 <= hour < 12:
    greeting = "Good morning"
elif 12 <= hour < 17:
    greeting = "Good afternoon"
elif 17 <= hour < 21:
    greeting = "Good evening"
else:
    greeting = "Good night"

print(f"{greeting}! The hour is {hour}.")
