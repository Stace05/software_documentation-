import json
from output_strategies import ConsoleOutputStrategy, KafkaOutputStrategy

class DataReader:
    def __init__(self, output_strategy):
        self.output_strategy = output_strategy

    def read_and_output(self, filepath: str, limit: int = 5):
        print(f"--- Починаємо читання файлу {filepath} ---")
        try:
            with open(filepath, 'r', encoding='utf-8') as file:
                for i, line in enumerate(file):
                    if i >= limit: 
                        break
                    
                    self.output_strategy.send_data(line.strip())
        except FileNotFoundError:
            print(f"Файл {filepath} не знайдено.")

if __name__ == "__main__":
    
    with open('config.json', 'r') as config_file:
        config = json.load(config_file)

    
    target = config.get("output_target")
    
    if target == "kafka":
        broker = config.get("kafka_broker")
        topic = config.get("kafka_topic")
        strategy = KafkaOutputStrategy(broker, topic)
        print("🔧 Обрано стратегію: KAFKA")
    else:
        strategy = ConsoleOutputStrategy()
        print("🔧 Обрано стратегію: КОНСОЛЬ")

    reader = DataReader(strategy)
    
    reader.read_and_output('data.csv', limit=5)