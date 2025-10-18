
"""
Task Description:

Your task is to create a Python program that calculates the area and the volume of a room based on user input for the width and length of the room. 
This exercise reinforces the concept of collecting user input, performing calculations, and displaying results.

Requirements:
    A. Write a Python program that does the following:
    1.
        Asks the user to enter the width of a room in meters.
        Asks the user to enter the length of the room in meters.
        Asks the user to enter the height of the room in meters.
        
    2.
        Calculates and displays the area and the volume of the room in square meters and cubic meters.
        Calculates and displays the area and the volume of the room in square milimiters and cubic milimeters.
    
    3.
        Determine the dominant dimension and display the result. 
        For instance, you might receive feedback like, 'The height of your room surpasses both its width and length'.
    
    B. Commit and push the file to Github into your personal folder of this week's branch...
"""


# 1
length = float(input("What is the length of the room?"))
width = float(input("What is the width of the room?"))
height = float(input("WHat is the height of the room?"))


# 2
area_m2 = length * width
volume_m3 = area_m2 * height

area_mm2 = area_m2 * ( 1000 ** 2 )
volume_mm3 = volume_m3 * ( 1000 ** 3 )


# 3
if length > width and width >= height:
    print("length is dominant")
elif width > length and length >= height:
    print("width is dominant")
else:
    print("height is dominant")

print(area_m2)
print(volume_m3)
print(area_mm2)
print(volume_mm3)