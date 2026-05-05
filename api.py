import requests

def get_dog():
    response = requests.get(f"https://dog-api.kinduff.com/api/facts")
    data = response.json()
    return {
        "name": data["name"],
        "protectiveness": data["protectiveness"],
        "trainability": data["trainability"]
    }

def get_cat():
    response = requests.get(f"https://api.api-ninjas.com/v1/cats")
    data = response.json()
    return {
        "name": data["name"],
        "family_friendly": data["family_friendly"],
        "playfulness": data["playfulness"]
    }

while True:
    print("What animal would you like to know about?")
    print("1. Dog")
    print("2. Cat")
    print("3. Exit")

    choice = input("Enter your animal choice: ")


    if choice == "1":
        print("Dog:")
        print(get_dog())
    elif choice == "2":
        print("Cat:")
        print(get_cat())
    elif choice == "3":
        break
    else:
        print("Invalid choice. Please try again.")
    
 