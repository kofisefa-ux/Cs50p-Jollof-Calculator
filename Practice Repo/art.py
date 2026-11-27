n = int(input("How many trips do you want to record? "))
print("--FILL THE FORM--")

trips = []  

while 0 < n:
    car = input("Car/Driver Label: ")
    distance = float(input("Distance in km: "))
    fuel_price = float(input("Fuel price per litre: "))
    fuel_used = float(input("Total fuel used: "))
    n -= 1
    
    trip_cost = fuel_used * fuel_price
    
    # Create a dictionary for this single trip and append it to the list
    trip_data = {
        "car": car,
        "distance": distance,
        "fuel_used": fuel_used,
        "cost": trip_cost
    }
    trips.append(trip_data)

# Step 4: Loop over trips to print details, add totals, and track the highest cost
total_distance = 0
total_fuel = 0
total_cost = 0
most_expensive = trips[0]  # Start by assuming the first trip is the most expensive

for trip in trips:
    # Print each trip's details (cost rounded to 2 decimal places)
    print(f"{trip['car']}: {trip['distance']} km, {trip['fuel_used']} L, Cost: {trip['cost']:.2f}")
    
    # Add up totals
    total_distance += trip["distance"]
    total_fuel += trip["fuel_used"]
    total_cost += trip["cost"]
    
    # Check if this trip is more expensive than the current highest
    if trip["cost"] > most_expensive["cost"]:
        most_expensive = trip

