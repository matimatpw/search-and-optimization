class Item:
    def __init__(self, id, position, rotation, size):
        self.id = id
        self.position = position
        self.rotation = rotation
        self.size = size

    def overlaps_with(self, other):
        for i in range(3):
            if not (self.position[i] + self.size[i] > other.position[i] and \
                    other.position[i] + other.size[i] > self.position[i]):
                return False
        return True

    def __repr__(self):
        return f"Item {self.id} - Position: {self.position}, Size: {self.size}"