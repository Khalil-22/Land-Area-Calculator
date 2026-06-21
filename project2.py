length=float(input("Enter the length of the land:"))
width=float(input("Enter the width of the land:"))
if length>width:
   Area=length*width
   print(f"Area of the land: {Area} m^2")
else:
   print("The length must be greater than the width.")