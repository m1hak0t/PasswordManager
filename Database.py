import json


class Database():
    #This class is created to wrap the json database and make it easier to work with it
    def __init__(self):
        self.path = "database.json"

    def append(self, service, mail, password):
        new_data = {
            f"{service}": {
                "email":
                    f"{mail}",
                "password":
                    f"{password}"
            }}
        with open("database.json", "r") as file:
            data = json.load(file)
            data.update(new_data)
        with open("database.json", "w") as file:
            json.dump(data, file, indent=4)

    def search(self, service):
        with open(self.path, "r") as file:
            data = json.load(file)
            if service in data:
                return data[service]
            else:
                return {}
