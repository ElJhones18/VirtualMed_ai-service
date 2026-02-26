def predict_risk(age: int, systolic_pressure: float, heart_rate: float):
    """
    SIMULACION de modelo predictivo.
    TODO: Reemplazar por modelo real
    """
    score = (age * 0.01) + (systolic_pressure * 0.002) + (heart_rate * 0.001)

    if score < 0.5:
        level = "Low"
    elif score < 1:
        level = "Medium"
    else:
        level = "High"

    return score, level