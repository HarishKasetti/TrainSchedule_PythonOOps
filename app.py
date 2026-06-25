import requests


class TrainSchedule:

    def __init__(self, api_key):
        self.api_key = api_key

    def fetch_schedule(self, train_number):

        url = f"https://indianrailapi.com/api/v2/TrainSchedule/apikey/{self.api_key}/TrainNumber/{train_number}/"

        try:
            response = requests.get(url)
            data = response.json()

            if data["ResponseCode"] != "200":
                print("Train not found")
                return

            self.display_train_details(data)

        except Exception as e:
            print("Error:", e)

    def display_train_details(self, data):

        print("\nTrain Information")
        print("-" * 40)

        print("Train Number :", data["Train"]["Number"])
        print("Train Name   :", data["Train"]["Name"])

        print("\nSchedule")
        print("-" * 80)

        print(
            f"{'Station':25}"
            f"{'Arrival':15}"
            f"{'Departure':15}"
            f"{'Distance'}"
        )

        print("-" * 80)

        for station in data["Route"]:

            print(
                f"{station['StationName']:25}"
                f"{station['ArrivalTime']:15}"
                f"{station['DepartureTime']:15}"
                f"{station['Distance']}"
            )


# Driver Code

api_key = "30c382602bfa67c8a7c580e6cfe2becb"

train_number = input("Enter Train Number: ")

train = TrainSchedule(api_key)

train.fetch_schedule(train_number)