from abc import ABC, abstractmethod
import json
from kafka import KafkaProducer

class IOutputStrategy(ABC):
    @abstractmethod
    def send_data(self, data: str):
        pass

class ConsoleOutputStrategy(IOutputStrategy):
    def send_data(self, data: str):
        print(f"[КОНСОЛЬ]: {data}")

class KafkaOutputStrategy(IOutputStrategy):
    def __init__(self, broker: str, topic: str):
        self.topic = topic
        self.broker = broker
        try:
            self.producer = KafkaProducer(
                bootstrap_servers=[self.broker],
                value_serializer=lambda v: json.dumps(v).encode('utf-8')
            )
        except Exception as e:
            self.producer = None
            print(f"⚠️ Увага: Не вдалося підключитися до Kafka на {self.broker}. Сервер Kafka запущено?")

    def send_data(self, data: str):
        if self.producer:
            self.producer.send(self.topic, {'message': data})
            self.producer.flush() 
        else:
            
            print(f"[ІМІТАЦІЯ KAFKA -> топік '{self.topic}']: {data}")