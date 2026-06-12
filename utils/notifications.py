def send_notification(message):

    print(
        f"Notification Sent Successfully: {message}"
    )

    return True


def appointment_notification():

    return send_notification(
        "Appointment Booked Successfully"
    )


def emergency_notification():

    return send_notification(
        "Emergency Alert Triggered"
    )