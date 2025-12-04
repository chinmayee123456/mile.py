import sys

if len(sys.argv) == 4:
    distance_travelled = float(sys.argv[1])
    fuel_used = float(sys.argv[2])
    mileage = float(sys.argv[3])
    print("User defined input")
else:
    distance_travelled = 40
    fuel_used = 10
    mileage = 4
    print("No input, taking default values")

print("--- Fuel Efficiency Report ---")
print("Distance Travelled:", distance_travelled)
print("Fuel Used:", fuel_used)
print("Mileage:", mileage)


