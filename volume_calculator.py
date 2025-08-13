import math

def volume_hemisphere(radius):
    return (2/3) * math.pi * radius ** 3

def volume_pyramid(base_area, height):
    return (1/3) * base_area * height

def volume_prism(base_area, height):
    return base_area * height

def volume_ellipsoid(a, b, c):
    return (4/3) * math.pi * a * b * c

def volume_torus(R, r):
    return (2 * math.pi ** 2) * R * (r ** 2)

print("                      Volume Calculator                     ")
print("------------------------------------------------------------")
print("\n1. Hemisphere")
print("2. Pyramid")
print("3. Prism")
print("4. Ellipsoid")
print("5. Torus")

choice = int(input("Enter your choice (1-5): "))

if choice == 1:
    r = float(input("Enter radius of hemisphere: "))
    print("Volume of Hemisphere is:", volume_hemisphere(r))

elif choice == 2:
    base = float(input("Enter base area of pyramid: "))
    h = float(input("Enter height: "))
    print("Volume of Pyramid is:", volume_pyramid(base, h))

elif choice == 3:
    base = float(input("Enter base area of prism: "))
    h = float(input("Enter height: "))
    print("Volume of Prism is:", volume_prism(base, h))

elif choice == 4:
    a = float(input("Enter semi-axis a: "))
    b = float(input("Enter semi-axis b: "))
    c = float(input("Enter semi-axis c: "))
    print("Volume of Ellipsoid is:", volume_ellipsoid(a, b, c))

elif choice == 5:
    R = float(input("Enter major radius (R): "))
    r = float(input("Enter minor radius (r): "))
    print("Volume of Torus is:", volume_torus(R, r))

else:
    print("Invalid choice! Please enter a number between 1 and 5.")
