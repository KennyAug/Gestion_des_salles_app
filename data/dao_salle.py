import json

import mysql


class DataSalle:
    def get_connection(self):
        with open("./data/config.json", "r",encoding="utf-8") as j:
            config = json.load(j)
        connection = mysql.connector.connect(
            host=config["host"],
            user=config["user"],
            password=config["password"],
            database=config["database"]
        )
        return connection
