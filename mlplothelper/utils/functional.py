from functools import reduce


def compose_functions(functions):
    """
    Combines multiple functions into one function using reduce.
    """

    # Inner function is a closure
    def composed(value):

        # Apply functions one by one
        return reduce(
            lambda current_value, function: function(current_value),
            functions,
            value
        )

    return composed


def apply_to_labels(labels, function):
    """
    Applies a function to all labels using map.
    """

    return list(map(function, labels))


def normalize_values(values):
    """
    Normalizes values between 0 and 1 using functional style.
    """

    min_value = min(values)
    max_value = max(values)

    if max_value == min_value:
        return [0 for value in values]

    return list(
        map(
            lambda value: (value - min_value) / (max_value - min_value),
            values
        )
    )