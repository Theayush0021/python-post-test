cities=["Bhopal", "Pune", "Nagpur", "Indore", "Jaipur", "Chennai", "Kolkata", "Goa"]

print("First 4 cities: ",cities[:4])
print("Last 4 cities: ",cities[4:8])

cities.append("Hydrabad")
print("After Adding: " , cities)

cities.pop(0)
print("After Deleting: ",cities)

cities_tuple = tuple(cities)
print("tuple: ", cities_tuple)