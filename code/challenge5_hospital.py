# challenge5_hospital.py

class Patient:
    def __init__(self, name):
        self.name = name


class Ward:
    def __init__(self, name):
        self.name = name
        self.patients = []

    def add_patient(self, patient):
        self.patients.append(patient)


class Hospital:
    def __init__(self, name):
        self.name = name
        self.wards = []

    def add_ward(self, ward):
        self.wards.append(ward)


class Surgeon:
    def __init__(self, name):
        self.name = name
        self.hospitals = []
        self.operated_patients = []

    def add_hospital(self, hospital):
        self.hospitals.append(hospital)

    def operate_patient(self, patient):
        self.operated_patients.append(patient)


class SeniorSurgeon(Surgeon):
    pass


class NonSeniorSurgeon(Surgeon):
    pass


# ---------------- DUMMY DATA ----------------

if __name__ == "__main__":

    # Hospitals
    hospital1 = Hospital("City Hospital")
    hospital2 = Hospital("Care Hospital")

    # Wards
    ward1 = Ward("ICU")
    ward2 = Ward("General")
    ward3 = Ward("Surgery")

    # Patients
    p1 = Patient("Arjun")
    p2 = Patient("Meena")
    p3 = Patient("Ravi")
    p4 = Patient("Sita")
    p5 = Patient("Kiran")

    # Assign patients to wards
    ward1.add_patient(p1)
    ward1.add_patient(p2)

    ward2.add_patient(p3)

    ward3.add_patient(p4)
    ward3.add_patient(p5)

    # Assign wards to hospitals
    hospital1.add_ward(ward1)
    hospital1.add_ward(ward2)

    hospital2.add_ward(ward3)

    # Surgeons
    surgeon1 = SeniorSurgeon("Dr. Sharma")
    surgeon2 = NonSeniorSurgeon("Dr. Kumar")

    # Assign hospitals to surgeons
    surgeon1.add_hospital(hospital1)
    surgeon1.add_hospital(hospital2)

    surgeon2.add_hospital(hospital1)

    # Operations
    surgeon1.operate_patient(p1)
    surgeon1.operate_patient(p4)

    surgeon2.operate_patient(p2)
    surgeon2.operate_patient(p3)

    surgeons = [surgeon1, surgeon2]
    wards = [ward1, ward2, ward3]

    # ---------------- REQUIRED OUTPUTS ----------------

    # 1. Total number of patients being operated
    total_operated = sum(len(s.operated_patients) for s in surgeons)
    print("Total number of patients operated:", total_operated)

    # 2. List all patients being operated by a surgeon
    for surgeon in surgeons:
        print(
            f"Patients operated by {surgeon.name}:",
            [p.name for p in surgeon.operated_patients]
        )

    # 3. List all patients admitted to a ward
    for ward in wards:
        print(
            f"Patients in ward {ward.name}:",
            [p.name for p in ward.patients]
        )
