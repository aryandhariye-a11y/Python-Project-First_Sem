"""
Hospital Management System
Name: Aryan Dhariye | ERP: RU-26-01912 | PS No.: 63
Guide: Rishabh Sir

Features: Add, view, search, update, delete patients; save/load CSV;
display disease-wise and age-wise charts using Matplotlib.

Install chart library: pip install matplotlib
"""

import csv
import os
from collections import Counter

CSV_FILE = "patients.csv"
patients = {}
next_patient_number = 101


def load_patients():
    global next_patient_number
    if not os.path.exists(CSV_FILE):
        return
    try:
        with open(CSV_FILE, "r", newline="", encoding="utf-8") as file:
            for row in csv.DictReader(file):
                pid = row.get("Patient ID", "").strip()
                try:
                    age = int(row.get("Age", ""))
                except (TypeError, ValueError):
                    continue
                if pid and 0 <= age <= 120:
                    patients[pid] = {
                        "Name": row.get("Name", "").strip(),
                        "Age": age,
                        "Disease": row.get("Disease", "").strip(),
                        "Doctor": row.get("Doctor", "").strip()
                    }
                    if pid.startswith("P") and pid[1:].isdigit():
                        next_patient_number = max(next_patient_number, int(pid[1:]) + 1)
        print(f"{len(patients)} patient record(s) loaded.")
    except OSError as error:
        print("Could not read CSV file:", error)


def save_to_csv():
    fields = ["Patient ID", "Name", "Age", "Disease", "Doctor"]
    try:
        with open(CSV_FILE, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=fields)
            writer.writeheader()
            for pid, data in patients.items():
                writer.writerow({
                    "Patient ID": pid, "Name": data["Name"], "Age": data["Age"],
                    "Disease": data["Disease"], "Doctor": data["Doctor"]
                })
        print(f"Records saved to {CSV_FILE}.")
    except OSError as error:
        print("Could not save CSV file:", error)


def add_patient():
    global next_patient_number
    name = input("Name: ").strip()
    if not name:
        print("Invalid name. Name cannot be empty. Patient not added.")
        return
    try:
        age = int(input("Age: ").strip())
        if not 0 <= age <= 120:
            raise ValueError
    except ValueError:
        print("Invalid age. Enter a number between 0 and 120. Patient not added.")
        return
    disease = input("Disease: ").strip()
    doctor = input("Doctor: ").strip()
    if not disease or not doctor:
        print("Disease and doctor cannot be empty. Patient not added.")
        return
    pid = f"P{next_patient_number}"
    next_patient_number += 1
    patients[pid] = {"Name": name, "Age": age, "Disease": disease, "Doctor": doctor}
    print(f"Patient added. ID: {pid} | {name} | {age} | {disease} | {doctor}")


def view_patients():
    if not patients:
        print("No patient records found.")
        return
    for pid, data in patients.items():
        print(f"ID: {pid} | Name: {data['Name']} | Age: {data['Age']} | "
              f"Disease: {data['Disease']} | Doctor: {data['Doctor']}")


def search_patient():
    pid = input("Enter Patient ID to search: ").strip().upper()
    if pid in patients:
        data = patients[pid]
        print(f"ID: {pid} | Name: {data['Name']} | Age: {data['Age']} | "
              f"Disease: {data['Disease']} | Doctor: {data['Doctor']}")
    else:
        print("Patient ID not found.")


def update_patient():
    pid = input("Enter Patient ID to update: ").strip().upper()
    if pid not in patients:
        print("Patient ID not found.")
        return
    data = patients[pid]
    print("Leave a field blank if you do not want to change it.")
    name = input(f"New Name [{data['Name']}]: ").strip()
    if name:
        data["Name"] = name
    age_text = input(f"New Age [{data['Age']}]: ").strip()
    if age_text:
        try:
            age = int(age_text)
            if not 0 <= age <= 120:
                raise ValueError
            data["Age"] = age
        except ValueError:
            print("Invalid age. Age was not changed.")
    disease = input(f"New Disease [{data['Disease']}]: ").strip()
    if disease:
        data["Disease"] = disease
    doctor = input(f"New Doctor [{data['Doctor']}]: ").strip()
    if doctor:
        data["Doctor"] = doctor
    print(f"Patient {pid} updated. Disease: {data['Disease']}")


def delete_patient():
    pid = input("Enter Patient ID to delete: ").strip().upper()
    if pid in patients:
        del patients[pid]
        print(f"Patient {pid} deleted. Total patients: {len(patients)}")
    else:
        print("Patient ID not found.")


def show_charts():
    if not patients:
        print("No patient records available to create charts.")
        return
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print("Matplotlib is not installed. Run: pip install matplotlib")
        return

    disease_counts = Counter(data["Disease"].strip().title() for data in patients.values())
    plt.figure(figsize=(9, 5))
    plt.bar(disease_counts.keys(), disease_counts.values())
    plt.title("Number of Patients by Disease")
    plt.xlabel("Disease")
    plt.ylabel("Number of Patients")
    plt.xticks(rotation=30, ha="right")
    plt.tight_layout()

    age_groups = {"0-17": 0, "18-35": 0, "36-60": 0, "61-120": 0}
    for data in patients.values():
        age = data["Age"]
        if age <= 17:
            age_groups["0-17"] += 1
        elif age <= 35:
            age_groups["18-35"] += 1
        elif age <= 60:
            age_groups["36-60"] += 1
        else:
            age_groups["61-120"] += 1

    plt.figure(figsize=(8, 5))
    plt.bar(age_groups.keys(), age_groups.values())
    plt.title("Number of Patients by Age Group")
    plt.xlabel("Age Group")
    plt.ylabel("Number of Patients")
    plt.tight_layout()
    plt.show()


def main():
    load_patients()
    while True:
        print("\n--- Hospital Management System ---")
        print("1. Add Patient")
        print("2. View All Patients")
        print("3. Search Patient by ID")
        print("4. Update Patient Details")
        print("5. Delete Patient")
        print("6. Save Records to CSV")
        print("7. Show Disease and Age Charts")
        print("8. Exit")
        choice = input("Enter your choice (1-8): ").strip()

        if choice == "1":
            add_patient()
        elif choice == "2":
            view_patients()
        elif choice == "3":
            search_patient()
        elif choice == "4":
            update_patient()
        elif choice == "5":
            delete_patient()
        elif choice == "6":
            save_to_csv()
        elif choice == "7":
            show_charts()
        elif choice == "8":
            save_to_csv()
            print("Thank you for using Hospital Management System.")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 8.")


if __name__ == "__main__":
    main()
