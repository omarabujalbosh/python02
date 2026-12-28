class GardenError(Exception):
    def __ini__(self, message: str = "Unknown plant error"):
        self.message = message
        super().__init__(self.message)

class PlantError(GardenError):
    def __ini__(self, message: str = "Unknown plant error"):
        self.message = message
        super().__init__(self.message)


class WaterError(GardenError):
    def __ini__(self, message: str = "Unknown plant error"):
        self.message = message
        super().__init__(self.message)



