from pyspark.sql import SparkSession
from pyspark.sql.functions import col, month, year, avg, round

def analyze_climate_data(input_path, output_path):
    print("Initializing Spark Session...")
    spark = SparkSession.builder \
        .appName("EarthScape_Climate_Analytics") \
        .getOrCreate()

    print(f"Reading dataset from {input_path}...")
    # Load the CSV data
    df = spark.read.csv(input_path, header=True, inferSchema=True)
    
    # Show initial schema and row count
    print("\n--- Initial Schema ---")
    df.printSchema()
    print(f"Total records ingested: {df.count()}")

    print("\nCleaning data (dropping nulls in critical columns)...")
    df_cleaned = df.dropna(subset=['Temperature_C', 'CO2_ppm', 'Timestamp'])

    print("Calculating Climate Trends (Monthly Averages)...")
    # Extract year and month from Timestamp
    df_trends = df_cleaned.withColumn("Year", year(col("Timestamp"))) \
                          .withColumn("Month", month(col("Timestamp")))

    # Calculate average metrics per month and region
    monthly_trends = df_trends.groupBy("Region", "Year", "Month") \
        .agg(
            round(avg("Temperature_C"), 2).alias("Avg_Temperature_C"),
            round(avg("Humidity_Percent"), 2).alias("Avg_Humidity"),
            round(avg("CO2_ppm"), 2).alias("Avg_CO2_ppm"),
            round(avg("WindSpeed_kmh"), 2).alias("Avg_WindSpeed"),
            round(avg("Precipitation_mm"), 2).alias("Avg_Precipitation"),
            round(avg("SeaLevelRise_mm"), 2).alias("Avg_SeaLevelRise")
        ) \
        .orderBy("Year", "Month", "Region")

    print("\n--- Processed Climate Trends (Sample) ---")
    monthly_trends.show(10)

    print(f"\nSaving analysis results to {output_path}...")
    # Save the processed data as Parquet (optimized for Hadoop/HDFS)
    monthly_trends.write.mode("overwrite").parquet(output_path)
    print("Processing complete!")

    spark.stop()

if __name__ == "__main__":
    # Local paths for testing; in production replace with HDFS paths like hdfs://localhost:9000/...
    input_file = "climate_data_synthetic.csv"
    output_dir = "processed_climate_trends"
    analyze_climate_data(input_file, output_dir)
