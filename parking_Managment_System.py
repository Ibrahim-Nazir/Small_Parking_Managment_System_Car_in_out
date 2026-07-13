from abc import ABC, abstractmethod
import time
import json
from pathlib import Path

##---- Database Section 

SCRIPT_DIR = Path(__file__).parent 
database = SCRIPT_DIR / "Parking_Data.json"
data = {"Bike": [], "Car": [], "Truck": []}


if database.exists():
    with open(database, 'r') as f:
        content = f.read()
        if content:
            data = json.loads(content)

def save():
    with open(database, "w") as f:
        json.dump(data, f, indent=4)
  
    print(f"\nVehicle Entery Sucessfuly")            

## --- Abstract Class Vehicle
class Vehicle(ABC):
    
    def Enter_Vehice_Data(self):
        self._Vehicle_Name = input("Vehicle Name:- ")
        self._Vehicle_Num = input("Vehicle Plate No:- ")
        self._Driver_Name = input("Driver Name:- ")
        self._Contect_Num = input("Contact Num:- ")

        all_tokens = [0]
        for category in data:
            for vehicle in data[category]:
                all_tokens.append(vehicle["Token Num"])
        
        self._Token_Num = max(all_tokens) + 1

        self._Raw_Time = time.time()
        current_time = time.localtime()
        readable_time = time.strftime("%Y-%m-%d %H:%M:%S", current_time)
        self._Enter_Timing = readable_time

    
   
        
    
        

##-----Derived Class 
class Moter_Bike(Vehicle):
    def Enter_Bike_Data(self):
        self.Enter_Vehice_Data()
        data['Bike'].append({
            "Vehicle Name": self._Vehicle_Name,
            "Vehicle Number": self._Vehicle_Num,
            "Driver Name": self._Driver_Name,
            "Contact Number": self._Contect_Num,
            "Token Num": self._Token_Num, 
            "Entery Timing": self._Enter_Timing,
            "Raw Timestamp": self._Raw_Time
        })
        save() 
    def Entery_Recipt_Print(self):
        print()
        print("----Bike Enetery Token---")
        print(f"Token No:- {self._Token_Num}")
        print(f"Bike Name {self._Vehicle_Name}")
        print(f"Bike Num {self._Vehicle_Num}")
        print(f"Enetry Timing:- {self._Enter_Timing}")   

##----Derived Class Car
class Car(Vehicle):
    def Enter_Car_Data(self):
        self.Enter_Vehice_Data()
        data['Car'].append({
            "Vehicle Name": self._Vehicle_Name,
            "Vehicle Number": self._Vehicle_Num,
            "Driver Name": self._Driver_Name,
            "Contact Number": self._Contect_Num,
            "Token Num": self._Token_Num, 
            "Entery Timing": self._Enter_Timing,
            "Raw Timestamp": self._Raw_Time
        })
        save() 
    def Entery_Recipt_Print(self):
        print()
        print("----Car Enetery Token---")
        print(f"Token No:- {self._Token_Num}")
        print(f"Car Name {self._Vehicle_Name}")
        print(f"Car Num {self._Vehicle_Num}")
        print(f"Enetry Timing:- {self._Enter_Timing}")   

##---Derived Class Truck
class Truck(Vehicle):
    def Enter_Truck_Data(self):
        self.Enter_Vehice_Data()
        data['Truck'].append({
            "Vehicle Name": self._Vehicle_Name,
            "Vehicle Number": self._Vehicle_Num,
            "Driver Name": self._Driver_Name,
            "Contact Number": self._Contect_Num,
            "Token Num": self._Token_Num, 
            "Entery Timing": self._Enter_Timing,
            "Raw Timestamp": self._Raw_Time
        })
        save() 
    def Entery_Recipt_Print(self):
        print()
        print("----Truck Enetery Token---")
        print(f"Token No:- {self._Token_Num}")
        print(f"Truck Name {self._Vehicle_Name}")
        print(f"Truck Num {self._Vehicle_Num}")
        print(f"Enetry Timing:- {self._Enter_Timing}")   

## --- Vehicle Exict Function
def Exit_Vehicle():
    vehicle_found=False
    print()
    print("----Exit Vehicle---")
    Find_Token=int(input("Exit Vehicle Token:- "))

    for categary in data:
        for vehicle in data[categary]:
            if vehicle["Token Num"] == Find_Token:
                print("---Parking Bill ----")
                print(f"Token Number: {vehicle['Token Num']}")       
                print(f"Vehicle Name: {vehicle['Vehicle Name']}")
                print(f"Vehicle Num: {vehicle['Vehicle Number']}")
                print()
                Charges=Calculate_Vehicle_Charges(vehicle['Raw Timestamp'],categary)
                print(f"Chrages : {Charges}")
                
                data[categary].remove(vehicle)
                save()
                vehicle_found=True
                break
        if vehicle_found==True:
            print(f"\nVehicle Exit Sucessfuly")
            break
    if not vehicle_found:
        print(f"{Find_Token} is wrong The vehicle are not Found")

##---Calcculate Vehicle Charges
def Calculate_Vehicle_Charges(Entery_Timestamp,categary):
    current_timestamp = time.time()
    Total_Sec=current_timestamp - Entery_Timestamp
    Total_Minutes=Total_Sec/60

    if categary == "Bike":
        Payment=Total_Minutes * 0.35
        return Payment
    elif categary == "Car":
        Payment=Total_Minutes * 0.70
        return Payment
    else:
        Payment=Total_Minutes * 1.3 
        return Payment


##----- Main Function 
def main():
    print()
    print("--Parking System---")
    print()
    print(f"Bike : {len(data['Bike'])}  |  Car : {len(data['Car'])}  |  Truck : {len(data['Truck'])}")
    print()
    print("Vehicle Entry Press 1:- ")
    print("Vehicle Exit  Press 2:- ")
    required_Choice = int(input("Select Operation :- "))

    print()
    print("---Vehicle Entery -----")
    print()
    if required_Choice == 1:
        print("Press 1 if Bike :- ")  
        print("Press 2 if Car :- ")
        print("Press 3 if Loader Truck :- ")
        choice = int(input("Select Vehicle Type insert Choice :- "))

        if choice == 1:
            MB1 = Moter_Bike()
            MB1.Enter_Bike_Data()
            MB1.Entery_Recipt_Print()
        elif choice == 2:
            C1=Car()
            C1.Enter_Car_Data()
            C1.Entery_Recipt_Print()
        elif choice == 3:
            T1=Truck()
            T1.Enter_Truck_Data()
            T1.Entery_Recipt_Print()
        else:
            print("Invalid Choice")

    elif required_Choice ==2:
        Exit_Vehicle()        

if __name__ == "__main__":
    main()