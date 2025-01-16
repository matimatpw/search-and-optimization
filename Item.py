class Item:
    def __init__(self, id, position, rotation, size):
        self.id = id
        self.position = position
        self.rotation = rotation
        self.size = size


    def __repr__(self):
        return f"Item {self.id} - Position: {self.position}, Rotation: {self.rotation}, Size: {self.size}"