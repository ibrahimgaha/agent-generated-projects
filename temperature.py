def celsius_to_fahrenheit(celsius):
    """Convert temperature from Celsius to Fahrenheit.

    Parameters
    ----------
    celsius : float or int
        Temperature in degrees Celsius.

    Returns
    -------
    float
        Temperature in degrees Fahrenheit.
    """
    return celsius * 9 / 5 + 32


def fahrenheit_to_celsius(fahrenheit):
    """Convert temperature from Fahrenheit to Celsius.

    Parameters
    ----------
    fahrenheit : float or int
        Temperature in degrees Fahrenheit.

    Returns
    -------
    float
        Temperature in degrees Celsius.
    """
    return (fahrenheit - 32) * 5 / 9
