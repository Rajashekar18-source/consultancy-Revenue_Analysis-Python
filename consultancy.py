import pandas as pd
import matplotlib.pyplot as plt

# Load data
clients = pd.read_csv("clients.csv")
projects = pd.read_csv("projects.csv")
revenue = pd.read_csv("revenue.csv")

# -------------------------------
# Client Management
# -------------------------------

def view_clients():
    print("\n--- Clients List ---")
    print(clients)

# -------------------------------
# Project Management
# -------------------------------
def view_projects():
    print("\n--- Projects List ---")
    print(projects)

# -------------------------------
# Revenue Analysis
# -------------------------------
def total_revenue():
    total = revenue['revenue'].sum()
    print("\nTotal Revenue:", total)

def monthly_revenue():
    monthly = revenue.groupby('month')['revenue'].sum()
    print("\nMonthly Revenue:")
    print(monthly)

    monthly.plot(kind='bar')
    plt.title("Monthly Revenue")
    plt.xlabel("Month")
    plt.ylabel("Revenue")
    plt.show()

def client_wise_revenue():
    client_rev = revenue.groupby('client_id')['revenue'].sum()
    print("\nClient-wise Revenue:")
    print(client_rev)

# -------------------------------
# Performance Analysis
# -------------------------------
def consultant_performance():
    merged = pd.merge(projects, revenue, on=['project_id', 'client_id'])
    performance = merged.groupby('consultant')['revenue'].sum()
    print("\nConsultant Performance:")
    print(performance)

    performance.plot(kind='pie', autopct='%1.1f%%')
    plt.title("Consultant Performance")
    plt.ylabel("")
    plt.show()

# -------------------------------
# Menu
# -------------------------------
def menu():
    while True:
        print("\n====== Consultancy Management System ======")
        print("1. View Clients")
        print("2. View Projects")
        print("3. Total Revenue")
        print("4. Monthly Revenue Report")
        print("5. Client-wise Revenue")
        print("6. Consultant Performance")
        print("7. Exit")

        choice = input("Enter choice: ")

        if choice == '1':
            view_clients()
        elif choice == '2':
            view_projects()
        elif choice == '3':
            total_revenue()
        elif choice == '4':
            monthly_revenue()
        elif choice == '5':
            client_wise_revenue()
        elif choice == '6':
            consultant_performance()
        elif choice == '7':
            print("Exiting system...")
            break
        else:
            print("Invalid choice!")

menu()
