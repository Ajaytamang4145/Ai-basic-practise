def diagnose(symptoms):
    symptoms = [s.lower() for s in symptoms]

    # Rules for diagnosis
    if "fever" in symptoms and "cough" in symptoms and "fatigue" in symptoms:
        return "You may have the Flu."
    elif "fever" in symptoms and "rash" in symptoms and "joint pain" in symptoms:
        return "You may have Dengue."
    elif "headache" in symptoms and "nausea" in symptoms and "sensitivity to light" in symptoms:
        return "You may have Migraine."
    elif "cough" in symptoms and "sore throat" in symptoms and "sneezing" in symptoms:
        return "You may have Common Cold."
    elif "chest pain" in symptoms and "shortness of breath" in symptoms:
        return "You may have a Heart Condition. Please consult a doctor immediately."
    else:
        return "Symptoms do not match known diseases. Please consult a doctor."

# ----------------------------
# Main Program Starts Here
# ----------------------------

print("Welcome to the Medical Expert System")
print("Please enter your symptoms one by one.")
print("Type 'done' when you are finished.\n")

user_symptoms = []

while True:
    symptom = input("Enter symptom: ")
    if symptom.lower() == 'done':
        break
    user_symptoms.append(symptom)
# Diagnose
result = diagnose(user_symptoms)
print("\nDiagnosis Result:")
print(result)
print("Name: Ajay Tamang, Roll no:94") 

