import json


class Credentials:
    def write_credentials(self, credentials):
        with open("credentials.txt", "w") as file:
            json.dump(credentials, file)

    @staticmethod
    def read_credentials(self):
        with open("credentials.txt", "r") as file:
            credentials = json.load(file)
            print(credentials)


if __name__ == "__main__":
    # json_credentials = {
    #     "client_id": "4e3d603e77004193916599000362d624",
    #     "client_secret": "49ddfa67853a4efa9f824152f1b102f7",
    # }
    credentials = Credentials()
    # credentials.write_credentials(json_credentials)
    credentials.read_credentials()
