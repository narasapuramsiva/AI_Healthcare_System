def predict_diabetes(glucose, bmi):

    if glucose > 140 or bmi > 30:
        return "High Diabetes Risk"

    return "Low Diabetes Risk"


def predict_recovery_days(severity):

    return severity * 3


def predict_bed_requirement(patients):

    return int(patients * 0.45)