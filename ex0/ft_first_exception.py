def input_temperature(temp_str: str) -> int:
    return int(temp_str)


def test_temperature() -> None:
    temp_str = "25"
    try:
        value = input_temperature(temp_str)
        print(f"Input data is '{value}'")
        print(f"Temperature is now {value}°C \n")
    except ValueError:
        print(f"Input data is '{temp_str}'")
        print("Caught input_temperature error:", end="")
        print(f"invalid literal for int() with base 10: '{temp_str}'\n")
    temp_str = "abc"
    try:
        value = input_temperature(temp_str)
        print(f"Input data is '{value}'")
        print(f"Temperature is now {value}°C\n")
    except ValueError:
        print(f"Input data is '{temp_str}'")
        print("Caught input_temperature error:", end="")
        print(f"invalid literal for int() with base 10: '{temp_str}' \n")
    finally:
        print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    print("=== Garden Temperature === \n")
    test_temperature()
