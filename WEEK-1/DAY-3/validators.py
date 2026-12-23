def get_integer(message: str) -> int:
    while True:
        try:
            value = int(input(message))
            return value
        except ValueError:
            print("Please enter a valid integer.")


def get_score(message: str) -> float:
    while True:
        try:
            score = float(input(message))
            if score < 0 or score > 100:
                raise ValueError("Score must be between 0 and 100.")
        except ValueError as e:
            print("Error:", e)
        else:
            return score
