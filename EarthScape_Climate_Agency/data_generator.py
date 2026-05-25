import csv
import random
from datetime import datetime, timedelta

def generate_synthetic_data(filename, num_records):
    # Defining regions to simulate data across different geographical locations
    regions = ['North America', 'South America', 'Europe', 'Africa', 'Asia', 'Oceania', 'Antarctica']
    
    headers = [
        'RecordID', 'Timestamp', 'Region', 'Temperature_C', 
        'Humidity_Percent', 'CO2_ppm', 'WindSpeed_kmh', 
        'Precipitation_mm', 'SeaLevelRise_mm'
    ]

    start_date = datetime(2020, 1, 1)

    print(f"Generating {num_records} records of synthetic climate data...")
    
    with open(filename, mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(headers)
        
        for i in range(1, num_records + 1):
            timestamp = start_date + timedelta(hours=i*6) # Data every 6 hours
            region = random.choice(regions)
            
            # Simulated data ranges based loosely on real-world possibilities
            temp = round(random.uniform(-30.0, 50.0), 2)
            humidity = round(random.uniform(10.0, 100.0), 2)
            co2 = round(random.uniform(380.0, 450.0), 2)
            wind_speed = round(random.uniform(0.0, 150.0), 2)
            precipitation = round(random.uniform(0.0, 50.0), 2)
            sea_level = round(random.uniform(0.0, 5.0), 2)
            
            writer.writerow([
                i, 
                timestamp.strftime('%Y-%m-%d %H:%M:%S'), 
                region, 
                temp, 
                humidity, 
                co2, 
                wind_speed, 
                precipitation, 
                sea_level
            ])
            
    print(f"Data generation complete. File saved as {filename}")

if __name__ == "__main__":
    generate_synthetic_data('climate_data_synthetic.csv', 10000)
