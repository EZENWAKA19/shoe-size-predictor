def predict_shoe_size(foot_length_cm):
    """
    Estimate approximate European shoe size from foot length.

    Parameters:
        foot_length_cm (float): Foot length in centimetres.

    Returns:
        int: Estimated European shoe size.
    """

    if not isinstance(foot_length_cm, (int, float)):
        raise TypeError("Foot length must be numeric.")

    if not 15 <= foot_length_cm <= 35:
        raise ValueError("Foot length must be between 15 and 35 cm.")

    shoe_size = round((foot_length_cm + 1.5) * 1.5)

    return shoe_size
