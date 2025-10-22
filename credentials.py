import json


def write_credentials(credentials):
    with open("credentials.txt", "w") as file:
        json.dump(credentials, file)


def read_credentials():
    with open("credentials.txt", "r") as file:
        credentials = json.load(file)
        client_id = credentials["client_id"]
        client_secret = credentials["client_secret"]
        return client_id, client_secret


if __name__ == "__main__":
    print("Spotify Credentials:")
    print(read_credentials())
