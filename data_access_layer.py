import csv
from interfaces import IDataAccessLayer

class SQLiteDataAccess(IDataAccessLayer):
    def __init__(self, session):
        self.session = session

    def read_csv(self, filepath: str) -> list:
        try:
            with open(filepath, mode='r', encoding='utf-8') as file:
                return list(csv.DictReader(file))
        except FileNotFoundError:
            print(f"Error: File {filepath} not found.")
            return []

    def save_entities(self, entities: list):
        self.session.add_all(entities)
        self.session.commit()