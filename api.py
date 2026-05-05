import requests

def get_golden_retriever():
    response = requests.get(f"https://api.api-ninjas.com/v1/dogs?name=golden%20retriever")
    data = response.json()
    return {
        "name": data["name"],
        "protectiveness": data["protectiveness"],
        "trainability": data["trainability"]
    }

""" def get_cat():
    response = requests.get(f"https://api.api-ninjas.com/v1/cats")
    data = response.json()
    return {
        "name": data["name"],
        "family_friendly": data["family_friendly"],
        "playfulness": data["playfulness"]
    }"""

while True:
    print("Which dog breed would you like to know about?")
    print("1. Golden Retriever")
    print("2. ")
    print("3. Exit")

    choice = input("Enter your animal choice: ")


    if choice == "1":
        print(get_golden_retriever())
    elif choice == "2":
        print("ge")
    elif choice == "3":
        break
    else:
        print("Invalid choice. Please try again.")
    
 