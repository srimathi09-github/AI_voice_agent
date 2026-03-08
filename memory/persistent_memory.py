patients = {}

def save_patient_data(patient_id, data):

    patients[patient_id] = data


def get_patient_data(patient_id):

    return patients.get(patient_id, {})