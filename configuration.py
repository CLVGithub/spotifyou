import json


def read_credentials():
    with open("configuration.txt", "r") as file:
        data = json.load(file)
        client_id = data["client_id"]
        client_secret = data["client_secret"]
        return client_id, client_secret


def read_configurations():
    with open("configuration.txt", "r") as file:
        data = json.load(file)
        return data


def write_data(data_dict: dict):
    data = {}
    with open("configuration.txt", "r") as file:
        data = json.load(file)
        cleaned_dict = {
            k: v for k, v in data_dict.items() if (v is not None) and (v != "")
        }
        print(f"cleaned_dictionary: {cleaned_dict}")
        data.update(cleaned_dict)
    with open("configuration.txt", "w") as file:
        json.dump(data, file)


# def set_download_folder(download_folder):
#     write_data({"download_folder": download_folder})
#
#
# def set_credentials(client_id, client_secret):
#     data_write = {"client_id": client_id, "client_secret": client_secret}
#     write_data(data_write)


if __name__ == "__main__":
    # set_download_folder("/mnt/External/Downloads")
    # print(json.dumps(read_configurations(), indent=2))
    pass
