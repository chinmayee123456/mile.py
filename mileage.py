import sys
if len(sys.argv)==4:
    distance_travelled=sys.argv[1]
    fuel_used=sys.argv[2]
    mileage=sys.argv[3]
    print("user defined input")
else:
    distance_travelled=40
    fuel_used=10
    mileage=4
    print("no input,take default values")
    print("---Fuel efficiency report---")
    print("distance travelled:")
    print("fuel used:")
    print("mileage:")