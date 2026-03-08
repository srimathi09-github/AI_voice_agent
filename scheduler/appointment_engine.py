appointments = []

doctor_schedule = {
    "cardiologist": ["10:00", "12:00", "15:00"]
}

def check_availability(doctor):

    return doctor_schedule.get(doctor, [])


def book_appointment(patient_id, doctor, time):

    for appt in appointments:

        if appt["doctor"] == doctor and appt["time"] == time:

            return "Slot already booked"

    appointment = {
        "patient_id": patient_id,
        "doctor": doctor,
        "time": time
    }

    appointments.append(appointment)

    return "Appointment booked"


def cancel_appointment(patient_id):

    global appointments

    appointments = [a for a in appointments if a["patient_id"] != patient_id]

    return "Appointment cancelled"