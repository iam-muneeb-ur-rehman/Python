"""A chain of three classes."""


class Device:
    def info(self):
        return "device"


class Sensor(Device):
    def info(self):
        return super().info() + " > sensor"


class RadarSensor(Sensor):
    def info(self):
        return super().info() + " > radar"


print(RadarSensor().info())
print([cls.__name__ for cls in RadarSensor.__mro__])
