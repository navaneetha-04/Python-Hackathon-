
import json

D = ["Dr.Rahul", "Dr.Abirami", "Dr.Raaghav"]
B = []
C = []

print("Available Doctors:")
for d in D:
    print(d)


def book():
    patient = input("Enter patient name: ")
    doctor = input("Enter doctor name: ")
    time = input("Enter appointment time: ")

    if doctor not in D:
        print("Doctor not found")

    else:
        booking = [patient, doctor, time]
        B.append(booking)
        print("Appointment booked successfully!")


def cancel():
    patient = input("Enter patient name: ")

    for b in B:
        if b[0] == patient:
            C.append(b)
            B.remove(b)
            print("Appointment cancelled")
            return

    print("Booking not found")


def display():
    print("\nAppointment Details")

    if len(B) == 0:
        print("No appointments found")

    else:
        for b in B:
            print("Patient:", b[0])
            print("Doctor:", b[1])
            print("Time:", b[2])


def save():
    data = {
        "Bookings": B,
        "Cancelled": C
    }

    with open("clinic.json", "w") as f:
        json.dump(data, f, indent=4)

    print("Data saved successfully")


while True:
    print("\n1. Book Appointment")
    print("2. Cancel Appointment")
    print("3. Display Appointments")
    print("4. Save Data")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        book()

    elif choice == "2":
        cancel()

    elif choice == "3":
        display()

    elif choice == "4":
        save()

    elif choice == "5":
        print("Thank you!")
        break

    else:
        print("Invalid choice")



   
    
