patients = [
    {"Name": "Suhaib", "Age": 45, "Heart Rate": 72, "Oxygen Saturation": 98},
    {"Name": "Khan", "Age": 60, "Heart Rate": 110, "Oxygen Saturation": 92},
    {"Name": "Sam", "Age": 35, "Heart Rate": 55, "Oxygen Saturation": 96},
    {"Name": "KAvin", "Age": 70, "Heart Rate": 105, "Oxygen Saturation": 90}
]

print("Patient Details:")
for patient in patients:
    print(patient)

critical_patients = []

print("\nPatient Status:")
for patient in patients:
    hr = patient["Heart Rate"]
    oxy = patient["Oxygen Saturation"]

    if oxy < 95 and (hr < 60 or hr > 100):
        status = "Critical"
        critical_patients.append(patient)
    elif oxy < 95 or hr < 60 or hr > 100:
        status = "Observation"
    else:
        status = "Normal"

    print(patient["Name"], "-", status)

print("\nCritical Patients:")
for patient in critical_patients:
    print(patient)

if critical_patients:
    avg_age = sum(p["Age"] for p in critical_patients) / len(critical_patients)
    print("\nAverage Age of Critical Patients:", avg_age)
else:
    print("\nNo Critical Patients")

print("\nPatients Sorted by Oxygen Saturation:")
sorted_patients = sorted(patients, key=lambda x: x["Oxygen Saturation"])
for patient in sorted_patients:
    print(patient["Name"], "-", patient["Oxygen Saturation"])