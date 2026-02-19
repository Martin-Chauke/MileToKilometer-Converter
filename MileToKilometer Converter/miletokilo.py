import math
import pyfiglet

#Function to convert the distances
def Convert( distance):
    #We know that 1 mile = 1.609 km
    kilo=distance*1.609
    return kilo


def print_welcome_message():
    try:
        # Create ASCII art text
        ascii_banner = pyfiglet.figlet_format("Miles-KM Converter")
        print(ascii_banner)
    except Exception as e:
        print(f"Error, art cannnot be generated {e}")

print_welcome_message()
choice=1
while choice==1: 
   

    try:
        distance=float(input("Enter the distance in miles:"))
        ds=Convert(distance)
        ##Round up the value to 2 decimal places
        ds=round(ds,2)
        print(f"{distance} miles is equal to {ds} kilometers. \n")
    except:
        print("Error 404 in input or calcualtion. Try again!!")

    try:
        choice=int(input("Do you want to continue? [0/1]\n"))
    except ValueError:
        choice=0
    if(choice==0):
        print("\nHope you found me useful! Bye👋🏾👋🏾\n")
        break
    else:
        continue
