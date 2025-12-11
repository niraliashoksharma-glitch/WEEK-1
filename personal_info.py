#static variables
name="Purva"
age=20
city="Pune"
hobby="drawing"

#dynamic variable

color=input("Enter color:")
if color.strip()=="":
    print("color not provided")

food=input("enter food:")
if food.strip()=="":
    print("food not provided")

#calculating age in months

calc_age=age*12

#printing formatted output

print("\n==============================")
print("     PERSONAL INFORMATION")
print("==============================")
print(f"Name: {name}")
print(f"Age: {age} ({calc_age} months old)")
print(f"City: {city}")
print(f"Hobby: {hobby}")
print("\nFavorite Color:", color)
print("Favorite Food:", food)
print("==============================")
print("Thank you for using the program!")
