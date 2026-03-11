while True:

    print("\nINTERNSHIP APPLICATION TRACKER")
    print("1. Add Internship Application")
    print("2. View Applications")
    print("3. Delete Internship")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        company = input("Enter Company Name: ")
        role = input("Enter Role: ")
        date = input("Enter Date Applied: ")
        status = input("Enter Status: ")

        file = open("internships.csv", "a")
        file.write(company + "," + role + "," + date + "," + status + "\n")
        file.close()

        print("Internship Saved Successfully!")

    elif choice == "2":
        print("\nSaved Applications:\n")
        print("Company\t\tRole\t\tDate\t\tStatus")
        print("------------------------------------------------")

        file = open("internships.csv", "r")
        for line in file:
            company, role, date, status = line.strip().split(",")
            print(company,"\t",role,"\t",date,"\t",status)
        file.close()

    elif choice == "3":
        company_name = input("Enter company name to delete: ")

        file = open("internships.csv", "r")
        lines = file.readlines()
        file.close()

        file = open("internships.csv", "w")

        for line in lines:
            if company_name not in line:
                file.write(line)

        file.close()

        print("Internship deleted if it existed.")

    elif choice == "4":
        print("Exiting Program")
        break
