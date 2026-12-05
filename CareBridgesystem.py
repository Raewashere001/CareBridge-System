
# CareBridge Patient Monitoring System

users = {}
readings = []

next_patient_id = 1
next_doctor_id = 1

VITAL_RATES = {
    "heart_rate": (60, 100),
    "temperature": (36.0, 37.5),
    "respiratory_rate": (12, 20)
}

def get_text(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Input cannot be empty.")


def get_number(prompt, minimum, maximum):
    while True:
        try:
            value = int(input(prompt))
            if minimum <= value <= maximum:
                return value
            print("Enter a number between", minimum, "and", maximum)
        except ValueError:
            print("Please enter a valid whole number.")


def get_temperature():
    while True:
        try:
            value = float(input("Temperature in Celsius: "))
            if 25 <= value <= 45:
                return value
            print("Enter a temperature between 25 and 45.")
        except ValueError:
            print("Please enter a valid number.")

# Where the user signs up for the first time on the CareBridge system

def register_user():
    global next_patient_id, next_doctor_id

    print("\n1. Register Patient")
    print("2. Register Doctor")
    choice = get_number("Choose account type: ", 1, 2)

    first_name = get_text("First name: ")
    last_name = get_text("Last name: ")

    if choice == 1:
        user_id = "P" + str(next_patient_id).zfill(3)
        next_patient_id += 1

        print("\nChoose Patient Monitoring Type")
        print("1. Remote Patient")
        print("2. In-Hospital Patient")

        monitoring_choice = get_number("Choose an option: ", 1, 2)

        if monitoring_choice == 1:
            monitoring_type = "Remote"
        else:
            monitoring_type = "In-Hospital"

        users[user_id] = {
            "first_name": first_name,
            "last_name": last_name,
            "role": "patient",
            "age": get_number("Age: ", 0, 120),
            "gender": get_text("Gender: "),
            "height": get_number("Height in cm: ", 30, 250),
            "monitoring_type": monitoring_type
        }

        print("Patient registered successfully.")

    else:
        user_id = "D" + str(next_doctor_id).zfill(3)
        next_doctor_id += 1

        users[user_id] = {
            "first_name": first_name,
            "last_name": last_name,
            "role": "doctor",
            "speciality": get_text("Doctor's speciality: ")
        }

        print("Doctor registered successfully.")

    print("Your CareBridge ID is:", user_id)

# Where the user logs into the CareBridge system

def login_user():
    name = get_text("First name: ").lower()
    surname = get_text("Last name: ").lower()
    user_id = get_text("CareBridge ID: ").upper()

    user = users.get(user_id)

    if (user and user["first_name"].lower() == name
            and user["last_name"].lower() == surname):

        if user["role"] == "patient":
            patient_menu(user_id)
        else:
            doctor_menu()

    else:
        print("User not found. Please check your details.")


def display_patient(user_id):
    patient = users[user_id]

    print("\nPatient ID:", user_id)
    print("Name:", patient["first_name"], patient["last_name"])
    print("Age:", patient["age"])
    print("Gender:", patient["gender"])
    print("Height:", patient["height"], "cm")
    print("Monitoring Type:", patient["monitoring_type"])

#Where a patient updates their personal info

def update_patient(user_id):
    patient = users[user_id]

    print("\n1. Update Age")
    print("2. Update Gender")
    print("3. Update Height")
    print("4. Update Monitoring Type")

    choice = get_number("Choose what to update: ", 1, 4)

    if choice == 1:
        patient["age"] = get_number("New age: ", 0, 120)
    elif choice == 2:
        patient["gender"] = get_text("New gender: ")
    elif choice == 3:
        patient["height"] = get_number("New height in cm: ", 30, 250)
    else:
        print("1. Remote Patient")
        print("2. In-Hospital Patient")

        monitoring_choice = get_number("Choose an option: ", 1, 2)

        if monitoring_choice == 1:
            patient["monitoring_type"] = "Remote"
        else:
            patient["monitoring_type"] = "In-Hospital"

    print("Patient information updated.")


#Where a doctor or patient can check the patient reading

def check_reading(reading):
    print("\n--- Vital Sign Reading Check ---")

    alerts = []

    systolic = reading["systolic"]
    diastolic = reading["diastolic"]

    if systolic >= 180 or diastolic >= 120:
        alerts.append("Blood pressure is extremely high.")
    elif systolic >= 140 or diastolic >= 90:
        alerts.append("Blood pressure is above the vital limit.")
    elif systolic < 90 or diastolic < 60:
        alerts.append("Blood pressure is below the vital limit.")

    heart_rate = reading["heart_rate"]
    low, high = VITAL_RATES["heart_rate"]

    if heart_rate < low or heart_rate > high:
        alerts.append("Heart rate is outside the vital limit.")

    temperature = reading["temperature"]
    low, high = VITAL_RATES["temperature"]

    if temperature < low or temperature > high:
        alerts.append("Temperature is outside the vital limit.")

    breathing = reading["breathing"]
    low, high = VITAL_RATES["respiratory_rate"]

    if breathing < low or breathing > high:
        alerts.append("Respiratory rate is outside the vital limit.")

    if alerts:
        for alert in alerts:
            print("VITAL SIGN ALERT:", alert)
        print("The reading requires appropriate human review.")
    else:
        print("No vital sign alerts were triggered.")


# Where a patient add the vital sign reading

def add_reading(user_id):
    print("\nEnter the patient's vital-sign readings.")

    temperature = get_temperature()
    heart_rate = get_number("Heart rate (bpm): ", 20, 250)
    systolic = get_number("Systolic blood pressure: ", 40, 300)
    diastolic = get_number("Diastolic blood pressure: ", 20, 200)

    while systolic <= diastolic:
        print("Systolic pressure must be greater than diastolic pressure.")
        systolic = get_number("Systolic blood pressure: ", 40, 300)
        diastolic = get_number("Diastolic blood pressure: ", 20, 200)

    breathing = get_number("Respiratory rate: ", 5, 80)

    reading = {
        "patient_id": user_id,
        "temperature": temperature,
        "heart_rate": heart_rate,
        "systolic": systolic,
        "diastolic": diastolic,
        "breathing": breathing
    }

    readings.append(reading)

    print("Reading saved for this session.")
    check_reading(reading)

# Where the doctor and patient can review the patients reading
def view_readings(patient_id):
    found = False

    for number, reading in enumerate(readings, start=1):
        if reading["patient_id"] == patient_id:
            found = True
            print("\nReading", number)
            print("Temperature:", reading["temperature"], "C")
            print("Heart rate:", reading["heart_rate"], "bpm")
            print("Blood pressure:",
                  reading["systolic"], "/", reading["diastolic"])
            print("Respiratory rate:", reading["breathing"])

    if not found:
        print("No readings have been recorded for this patient.")

#Menu displayed to patients

def patient_menu(user_id):
    while True:
        print("\n--- Patient Menu ---")
        print("1. View My Information")
        print("2. Update My Information")
        print("3. Add Vital-Sign Reading")
        print("4. View My Readings")
        print("5. Log Out")

        choice = get_number("Choose an option: ", 1, 5)

        if choice == 1:
            display_patient(user_id)
        elif choice == 2:
            update_patient(user_id)
        elif choice == 3:
            add_reading(user_id)
        elif choice == 4:
            view_readings(user_id)
        else:
            break

#Menu displayed to the doctors

def doctor_menu():
    while True:
        print("\n--- Doctor Menu ---")
        print("1. Display All Patients")
        print("2. Search for Patient")
        print("3. View Patient Readings")
        print("4. Update Patient Information")
        print("5. Remove Patient")
        print("6. Log Out")

        choice = get_number("Choose an option: ", 1, 6)

        patient_ids = [
            user_id for user_id in users
            if users[user_id]["role"] == "patient"
        ]

        if choice == 1:
            if not patient_ids:
                print("No patients registered.")
            else:
                for user_id in patient_ids:
                    display_patient(user_id)

        elif choice in (2, 3, 4, 5):
            user_id = get_text("Enter patient ID: ").upper()

            if user_id not in patient_ids:
                print("Patient not found.")
            elif choice == 2:
                display_patient(user_id)
            elif choice == 3:
                view_readings(user_id)
            elif choice == 4:
                update_patient(user_id)
            else:
                confirm = get_text(
                    "Remove this patient? (yes/no): "
                ).lower()

                if confirm == "yes":
                    del users[user_id]
                    readings[:] = [
                        reading for reading in readings
                        if reading["patient_id"] != user_id
                    ]
                    print("Patient removed.")
                else:
                    print("Removal cancelled.")

        else:
            break

#Menu upon using the system

def main():
    while True:
        print("\n===== Welcome to CareBridge =====")
        print("1. New User")
        print("2. Returning User")
        print("3. Exit")

        choice = get_number("Choose an option: ", 1, 3)

        if choice == 1:
            register_user()
        elif choice == 2:
            login_user()
        else:
            print("Thank you for using CareBridge.")
            break


if __name__ == "__main__":
    main()

