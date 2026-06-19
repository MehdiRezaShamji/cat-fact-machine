import requests


def fetch_fact():
    response = requests.get("https://catfact.ninja/fact")
    if response.status_code != 200:
        print("Error, please try again later.")
        return None
    else:
        data_parse = response.json()
        print(f"Fact: {data_parse['fact']}")

    while True:
        again = input("Get another? (y/n): ").lower()
        if again == "y":
            response = requests.get("https://catfact.ninja/fact")
            if response.status_code != 200:
                print("Error, please try again later.")
                return None
            else:
                data = response.json()
                print(data["fact"])
        elif again == "n":
            print("Goodbye!")
            break
        else:
            print("Type only these letter(y/n)")


fetch_fact()
