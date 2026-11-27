vehicle = input("Enter vehicle type: ").lower()
hours = float(input("Enter parking hours: "))

if vehicle == "two-wheeler":
    rate = 20
elif vehicle == "four-wheeler":
    rate = 50
elif vehicle == "heavy vehicle":
    rate = 100
else:
    print("Invalid vehicle type")
    rate = 0

fee = hours * rate

if rate != 0:
    print("Vehicle Type:", vehicle)
    print("Parking Duration:", hours, "hours")
    print("Total Parking Fee: Rs.", fee)