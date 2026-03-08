from scheduler.appointment_engine import (
    check_availability,
    book_appointment,
    cancel_appointment,
)

def availability_tool(doctor):
    return check_availability(doctor)

def booking_tool(patient_id, doctor, time):
    return book_appointment(patient_id, doctor, time)

def cancel_tool(patient_id):
    return cancel_appointment(patient_id)