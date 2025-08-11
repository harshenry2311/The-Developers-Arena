temperatures = []
n = int(input("How many temperature readings? "))

for i in range(n):
    temp = float(input(f"Enter temperature {i+1}: "))
    temperatures.append(temp)

average_temp = sum(temperatures) / len(temperatures)
print(f"Average temperature: {average_temp:.2f}°C")
