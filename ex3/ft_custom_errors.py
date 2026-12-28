class GardenError(Exception):
    def __init__(self, message: str = "Unknown plant error"):
        self.message = message
        super().__init__(self.message)


class PlantError(GardenError):
    def __init__(self, message: str = "Unknown plant error"):
        self.message = message
        super().__init__(self.message)


class WaterError(GardenError):
    def __init__(self, message: str = "Unknown plant error"):
        self.message = message
        super().__init__(self.message)


def plant_error() -> None:
    raise PlantError("The tomato plant is wilting!")


def water_error() -> None:
    raise WaterError("Not enough water in the tank!")


def test_custom_errors() -> None:
    try:
        print("Testing PlantError...")
        plant_error()
    except PlantError as err:
        print(f"Caught PlantError: {err}\n")

    try:
        print("Testing WaterError...")
        water_error()
    except WaterError as err:
        print(f"Caught PlantError: {err}\n")

    for check in (plant_error, water_error):
        try:
            check()
        except GardenError as err:
            print(f"Caught GardenErro: {err}")
    print("\nAll custom error types work correctly!")


if __name__ == "__main__":
    print("=== Custom Garden Errors Demo ===\n")
    test_custom_errors()
