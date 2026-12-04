patient = {}

def addPatient():
  print("================")
  print("Adding Patient")
  print("================")

  try:
    patient_Id = int(input("Enter Patient ID: "))
    if (patient_Id <= 0 or patient_Id in patient):
      print("Invalid or duplicate Patient ID.")
      return
      
    monitoring_Type = int(input("Enter Patient Monitoring Type (1) - Remote || (2) - In-Hospital: "))
    if ((monitoring_Type != 1) and (monitoring_Type != 2)):
      print("Monitoring type must be 1 or 2.")
      return
      
    patient_Name = input("Enter Patient Name: ")
    
    patient_Age = int(input("Enter Patient Age: "))
    if (patient_Age <= 0):
      print("Invalid age entered.")
      return
      
    patient_Gender = input("Enter Patient Gender: ")
    
    patient_height = int(input("Enter Patient Height(cm): "))
    if (patient_height <= 0):
      print("Invalid height entered.")
      return
    
    temperature = float(input("Enter temperature(°C): "))
    heart_rate = int(input("Enter heart rate: "))
    systolic_bp = int(input( "Enter systolic blood pressure: "))
    diastolic_bp = int (input("Enter diastolic blood pressure: "))
    respiratory_rate = int (input("Enter respiratory rate: "))

    if (temperature <= 0 or heart_rate <= 0 or systolic_bp <= 0 or diastolic_bp <= 0 or respiratory_rate <= 0):
      print("All vital signs must be greater than 0.")
      return
      
  except ValueError:
    print("Invaild Values. Ensure to enter number values for ID, Monitoring Type, Temp., Heart Rate, Systolic BP, Diastolic BP and Respiratory Rate")

  patient[patient_Id] = {
    "monitoring_Type": monitoring_Type,
    "patient_Name": patient_Name,
    "patient_Age": patient_Age,
    "patient_Gender": patient_Gender,
    "patient_Height": patient_height,
    "temperature": temperature,
    "heart_rate": heart_rate,
    "systolic_bp": systolic_bp,
    "diastolic_bp": diastolic_bp,
    "respiratory_rate": respiratory_rate,
  }
  
  print(f"Added patient {patient_Id}.")

def updatePatient():
    print("================")
    print("Update Patient")
    print("================")

    patient_Id = int(input("Enter patient ID to update: "))
    record = patient.get(patient_Id)

    if record is None:
        print("Patient ID does not Exist.")
        return

    print(f"Updating {patient_Id} ({record['patient_Name']}).")

    record["monitoring_Type"] = int(input("Enter Patient Monitoring Type (1) - Remote || (2) - In-Hospital: "))
    if ((record["monitoring_Type"] != 1) and (record["monitoring_Type"] != 2)):
      print("Monitoring type must be 1 or 2.")
      return
    
    record["patient_Name"] = input("Enter Patient Name: ")
  
    record["patient_Age"] = int(input("Enter Patient Age: "))
    if (record["patient_Age"] <= 0):
      print("Invalid age entered.")
      return
    
    record["patient_Gender"] = input("Enter Patient Gender: ")
  
    record["patient_Height"] = int(input("Enter Patient Height(cm): "))
    if (record["patient_Height"] <= 0):
      print("Invalid height entered.")
      return
    
    record["temperature"] = float(input("Enter temperature(°C): "))
    record["heart_rate"] = int(input("Enter heart rate: "))
    record["systolic_bp"] = int(input("Enter systolic blood pressure: "))
    record["diastolic_bp"] = int(input("Enter diastolic blood pressure: "))
    record["respiratory_rate"] = int(input("Enter respiratory rate: "))

    if (record["temperature"] <= 0 or record["heart_rate"] <= 0 or record["systolic_bp"] <= 0 or record["diastolic_bp"] <= 0 or record["respiratory_rate"] <= 0):
      print("All vital signs must be greater than 0.")
      return

    print("Patient record updated.")

def displayPatients():
  print("====================")
  print("Displaying Patients")
  print("====================")

  if not patient:
    print("No patient records found.")
    return
    
  for patient_Id, record in patient.items():
    if(record["monitoring_Type"] == 1):
      mode = "Remote"
      
    if(record["monitoring_Type"] == 2):
      mode = "In-Hospital"

    print(f"ID: {patient_Id}")
    print(f"Name: {record['patient_Name']}")
    print(f"Age: {record['patient_Age']}")
    print(f"Gender: {record['patient_Gender']}")
    print(f"Height: {record['patient_Height']}cm")
    print(f"Monitoring Type: {mode}")
    print(f"Temp: {record['temperature']}°C")
    print(f"Heat Rate: {record['heart_rate']}")
    print(f"Blood Pressure: {record['systolic_bp']}/{record['diastolic_bp']}")
    print(f"Respritatory: {record['respiratory_rate']}")

def searchPatient():
  searchId = int(input("Enter patient ID: "))
  matches = []
  
  for patient_Id, record in patient.items():
        if (searchId == patient_Id):
            matches.append((patient_Id, record))
          
  if not matches:
    print("No matching patient found.")
    return

  for patient_Id, record in matches:
    if(record["monitoring_Type"] == 1):
      mode = "Remote"
      
    if(record["monitoring_Type"] == 2):
      mode = "In-Hospital"

    print(f"ID: {patient_Id}")
    print(f"Name: {record['patient_Name']}")
    print(f"Age: {record['patient_Age']}")
    print(f"Gender: {record['patient_Gender']}")
    print(f"Height: {record['patient_Height']}cm")
    print(f"Monitoring Type: {mode}")
    print(f"Temp: {record['temperature']}°C")
    print(f"Heat Rate: {record['heart_rate']}")
    print(f"Blood Pressure: {record['systolic_bp']}/{record['diastolic_bp']}")
    print(f"Respritatory: {record['respiratory_rate']}")

def removePatient():
    print("=================")
    print("Removing Patient")
    print("=================")
  
    patient_Id = int(input("Enter patient ID to Remove: "))
    record = patient.get(patient_Id)

    if record is None:
        print("Patient ID does not Exist.")
        return

    del patient[patient_Id]
    print("Patient record deleted.")

def main():

    choice = 0
  
    while (choice != 6):
        print("\n==================================")
        print("CareBridge Patient Monitoring Menu")
        print("====================================")
        print("1. Add Patient")
        print("2. Update Patient")
        print("3. Display All Patients")
        print("4. Search Patient by ID")
        print("5. Remove Patient")
        print("6. Exit")

        choice = int(input("Enter your choice (1-6): "))

        if (choice == 1):
            addPatient()
        elif (choice == 2):
            updatePatient()
        elif (choice == 3):
            displayPatients()
        elif (choice == 4):
            searchPatient()
        elif (choice == 5):
            removePatient()
        elif (choice == 6):
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 6.")

main()
