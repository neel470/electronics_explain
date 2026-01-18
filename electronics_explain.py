print("===================================")
print("   ELECTRONICS WORKING EXPLAIN TOOL ")
print("===================================\n")

print("""
1. Phone
2. TV
3. AC
4. Fan
5. Cooler
6. WiFi
7. Charger
8. Setup Box
""")

choice = input("Enter a number (1-8): ")

data = {
    "1": "Phone works by using cellular networks to send and receive calls, messages, and internet data through radio signals.",

    "2": "TV works by receiving signals from cable, satellite, or the internet and converting them into audio and video on the screen.",

    "3": "AC works by removing heat from the room using a refrigerant system and releasing cool air inside.",

    "4": "Fan works by using an electric motor to rotate blades that move air and help cool the body.",

    "5": "Cooler works by evaporating water to reduce air temperature and then blowing cool air into the room.",

    "6": "WiFi works by sending internet data wirelessly from a router to devices using radio waves.",

    "7": "Charger works by converting high-voltage AC power into low-voltage DC power to safely charge devices.",

    "8": "Setup Box works by receiving digital TV signals and converting them into a format that can be displayed on a television."
}

print("\n-----------------------------------")
print("Result:\n")

if choice in data:
    print(data[choice])
else:
    print("Invalid input! Please enter a number between 1 and 8.")

