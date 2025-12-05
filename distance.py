def calculate_distance(speed, time):
    distance = speed * time
    return distance


speed = float(input("Enter the speed of the vehicle: "))
time = float(input("Enter the time traveled: "))


result = calculate_distance(speed, time)


print("Distance covered by the vehicle:", result)
