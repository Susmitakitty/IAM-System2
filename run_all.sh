#!/bin/bash

# Run all project scripts in order

echo "Starting Data Collection for 30 seconds..."

python data_collector.py --duration 30

echo "Analyzing data..."

python data_analyzer.py

echo "Generating PDF report..."

python generate_report.py

echo "Project execution completed."