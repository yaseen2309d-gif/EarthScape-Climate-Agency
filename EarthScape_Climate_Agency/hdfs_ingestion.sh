#!/bin/bash
# EarthScape Climate Agency - HDFS Data Ingestion Script
# This script creates the HDFS directory structure and ingests the raw data.

echo "Starting EarthScape HDFS Data Ingestion..."

# 1. Create the base HDFS directory structure as per the Schema
echo "Creating HDFS Directories..."
hdfs dfs -mkdir -p /earthscape/data/satellite_imagery/raw
hdfs dfs -mkdir -p /earthscape/data/satellite_imagery/processed
hdfs dfs -mkdir -p /earthscape/data/weather_records/raw
hdfs dfs -mkdir -p /earthscape/data/weather_records/processed
hdfs dfs -mkdir -p /earthscape/data/reference_data
hdfs dfs -mkdir -p /earthscape/models/predictive_models
hdfs dfs -mkdir -p /earthscape/logs/ingestion_logs
hdfs dfs -mkdir -p /earthscape/logs/processing_logs

# 2. Upload the synthetic dataset to HDFS
echo "Uploading climate_data_synthetic.csv to HDFS raw zone..."
hdfs dfs -put climate_data_synthetic.csv /earthscape/data/weather_records/raw/

# 3. Verify the upload
echo "Verifying file upload:"
hdfs dfs -ls /earthscape/data/weather_records/raw/

echo "Ingestion completed successfully."
