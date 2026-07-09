import requests

# Free API URL
API_URL = "https://jsonplaceholder.typicode.com/users"

def fetch_users():
    try:
        # Send GET request
        response = requests.get(API_URL, timeout=10)

        # Raise an exception if request failed
        response.raise_for_status()

        # Convert JSON response into Python objects
        users = response.json()

        print("\nUsers from API")
        print("-" * 40)

        for user in users:
            print(f"ID: {user['id']}")
            print(f"Name: {user['name']}")
            print(f"Email: {user['email']}")
            print(f"City: {user['address']['city']}")
            print("-" * 40)

        return users

    except requests.exceptions.HTTPError:
        print("HTTP Error occurred.")

    except requests.exceptions.ConnectionError:
        print("Connection Error.")

    except requests.exceptions.Timeout:
        print("Request Timed Out.")

    except Exception as e:
        print("Error:", e)

    return []


def search_user(users):
    keyword = input("\nEnter a name to search: ").lower()

    found = False

    for user in users:
        if keyword in user["name"].lower():
            found = True
            print("\nUser Found")
            print("Name :", user["name"])
            print("Email:", user["email"])
            print("Company:", user["company"]["name"])

    if not found:
        print("No matching user found.")


if __name__ == "__main__":
    users = fetch_users()

    if users:
        search_user(users)