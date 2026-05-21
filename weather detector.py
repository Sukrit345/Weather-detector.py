degree_celcius = float(input("Enter the temperature in  Celsius: "))
if degree_celcius > 27:
    print("The weather is hot and sunny")
elif degree_celcius > 20 and degree_celcius <= 27:
    print("The weather is pleasant")
elif degree_celcius > 10 and degree_celcius <= 20:
    print("The weather is cold")
else:    print("The weather is very cold")
