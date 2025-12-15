# Coral Reef Co. – Analytics Dashboard (CIS 3110 Project Two)

## Overview
Interactive analytics dashboard for a synthetic saltwater aquarium retail business (“Coral Reef Co.”).
Uses Bootstrap for layout and Chart.js for visualization.

## Requirements Met
- 5 synthetic CSV data sources
- 5 charts displayed
- 5 different chart types (no repeats): line, pie, bar, scatter, radar
- Bootstrap grid layout with multiple rows/columns and different chart sizes
- Each chart renders to a unique canvas id
- JavaScript loads and parses CSV files and feeds Chart.js

## Data Sources
Located in `/data`:
- monthly_sales.csv
- fish_sales.csv
- coral_revenue.csv
- tank_sizes.csv
- livestock_health.csv

## How to Run
1. Generate CSV data:
   ```bash
   python3 generate_data.py
