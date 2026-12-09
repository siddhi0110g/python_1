import random

readings=[]

for i in range(5):
    distance=random.randint(1, 100)
    readings.append(distance)

print("Sensor readings:", readings)

print("Nearest obstacle:", min(readings))

print("Farthest obstacle:", max(readings))

print("Average distance:", sum(readings) / len(readings))

print("Total readings:", len(readings))