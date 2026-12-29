"""Parking lot with fees by the hour."""

import math


class ParkingLot:
    RATE = 50

    def __init__(self, spaces):
        self.free, self.parked = list(range(spaces, 0, -1)), {}

    def enter(self, plate, hour):
        if not self.free:
            return f"{plate} -> full"
        space = self.free.pop()
        self.parked[plate] = (space, hour)
        return f"{plate} -> space {space}"

    def leave(self, plate, hour):
        space, arrived = self.parked.pop(plate)
        self.free.append(space)
        return f"{plate} pays Rs {max(1, math.ceil(hour - arrived)) * self.RATE}"


lot = ParkingLot(2)
print(lot.enter("LEA-101", 9))
print(lot.enter("ABC-202", 9.5))
print(lot.enter("XYZ-303", 10))
print(lot.leave("LEA-101", 11.25))
print(lot.enter("XYZ-303", 11.5))
