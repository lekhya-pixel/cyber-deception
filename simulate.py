
import requests
import time

BASE_URL = "http://127.0.0.1:5000"


def main():

    session = requests.Session()

    print("Starting synthetic attack simulation")

    # Test 1: Visit the decoy page
    session.get(BASE_URL + "/")
    print("Decoy page accessed")

    # Test 2: Generate repeated login attempts
    for i in range(6):

        session.post(
            BASE_URL + "/login",
            data={
                "username": f"demo_user_{i % 2}",
                "password": "SYNTHETIC-TEST-VALUE"
            }
        )

        print(f"Login attempt {i + 1} generated")

        time.sleep(0.2)

    # Test 3: Access monitored decoy paths
    paths = [
        "/admin",
        "/backup",
        "/config"
    ]

    for path in paths:

        session.get(BASE_URL + path)

        print(f"Decoy path accessed: {path}")

    print("Simulation completed successfully")


if __name__ == "__main__":
    main()
