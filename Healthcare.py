

patient = ("John Doe", 45, "120/80", 72)

print("Patient tuple:")
print(patient)



print("\nPatient's Age:", patient[1])
print("Patient's Heart Rate:", patient[3])



patient_list = list(patient)
patient_list[3] = 78 
updated_patient = tuple(patient_list)

print("\nUpdated patient tuple with new heart rate:")
print(updated_patient)



patients = (
    ("John Doe", 45, "120/80", 72),
    ("Jane Smith", 50, "130/85", 76),
    ("Alice Brown", 38, "110/70", 70),
    ("Bob White", 60, "140/90", 80),
    ("Eve Black", 29, "115/75", 68)
)


patient_names = [patient[0] for patient in patients]

print("\nNames of all patients:")
print(patient_names)
