import sys
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from db_models import Base
from interfaces import IPresentationLayer
from data_access_layer import SQLiteDataAccess
from business_logic_layer import BusinessLogic
from data_generator import generate_csv_file

class ConsolePresentationLayer(IPresentationLayer):
    def __init__(self, business_logic_layer: BusinessLogic):
        self.business_logic_layer = business_logic_layer

    def run(self):
        while True:
            print("\n" + "="*30)
            print("MENU")
            print("1. Generate CSV file (1000 rows)")
            print("2. Create DB and import data from CSV")
            print("3. Exit")
            print("="*30)
            
            choice = input("Choose an option (1-3): ").strip()

            if choice == '1':
                generate_csv_file('data.csv', 1000)
            elif choice == '2':
                print("Reading file and populating database...")
                self.business_logic_layer.process_and_import('data.csv')
            elif choice == '3':
                print("Exiting...")
                sys.exit(0)
            else:
                print("Unknown command. Please try again.")

if __name__ == "__main__":
    engine = create_engine('sqlite:///coursera_app.db', echo=False)
    Base.metadata.create_all(engine)
    
    Session = sessionmaker(bind=engine)
    session = Session()

    dataAccess_layer = SQLiteDataAccess(session)
    businessLogic_layer = BusinessLogic(dataAccess_layer)
    app = ConsolePresentationLayer(businessLogic_layer)

    app.run()