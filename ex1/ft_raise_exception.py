def input_temperature(temp_str: str) -> int:
    print(f"Input data is '{temp_str}'")
    value = int(temp_str)
    if value > 40:
        raise ValueError(f" {value}°C is too hot for plants (max 40°C)")
    if value < 0:
        raise ValueError(f" {value}°C is too cold for plants (min 0°C)")
    return value


def test_temperature() -> None:
    temp_str = "25"
    try:
        value = input_temperature(temp_str)
        print(f"Temperature is now {value}°C \n")
    except ValueError:
        print("Caught input_temperature error:", end="")
        print(f"invalid literal for int() with base 10: '{temp_str}'\n")

    temp_str = "abc"
    try:
        value = input_temperature(temp_str)
        print(f"Temperature is now {value}°C\n")
    except ValueError:
        print("Caught input_temperature error:", end="")
        print(f"invalid literal for int() with base 10: '{temp_str}' \n")

    temp_str = "100"
    try:
        value = input_temperature(temp_str)
        print(f"Temperature is now {value}°C \n")
    except ValueError as err:
        print(f"Caught input_temperature error: {err}\n")

    temp_str = "-50"
    try:
        value = input_temperature(temp_str)
        print(f"Temperature is now {value}°C \n")
    except ValueError as err:
        print(f"Caught input_temperature error: {err}\n")
    finally:
        print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    print("=== Garden Temperature === \n")
    test_temperature()
