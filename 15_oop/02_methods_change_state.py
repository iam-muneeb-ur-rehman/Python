"""Methods read and change the data of an object."""


class Light:
    def __init__(self):
        self.on = False
        self.brightness = 50

    def toggle(self):
        self.on = not self.on

    def dim(self, amount):
        self.brightness = max(0, self.brightness - amount)

    def status(self):
        return f"on at {self.brightness}%" if self.on else "off"


light = Light()
print(light.status())
light.toggle()
light.dim(20)
print(light.status())
