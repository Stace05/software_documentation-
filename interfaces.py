from abc import ABC, abstractmethod
from typing import List, Dict

class IDataAccessLayer(ABC):
    @abstractmethod
    def read_csv(self, filepath: str) -> List[Dict[str, str]]:
        pass

    @abstractmethod
    def save_entities(self, entities: list):
        pass

class IBusinessLogicLayer(ABC):
    @abstractmethod
    def process_and_import(self, filepath: str):
        pass

class IPresentationLayer(ABC):
    @abstractmethod
    def run(self):
        pass