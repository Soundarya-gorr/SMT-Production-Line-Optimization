import pandas as pd
import numpy as np

# Load the manufacturing defects dataset
df = pd.read_csv('manufacturing_defects.csv')

# Create SMT-specific dataset by adapting the manufacturing data
np.random.seed(42)  # For reproducible results

# Create SMT-relevant columns
smt_data = pd.DataFrame()

# PCB ID
smt_data['PCB_ID'] = range(1, len(df) + 1)

# Map manufacturing data to SMT processes
smt_data['Printer_Time'] = np.clip(df['ProductionVolume'] * 0.02 + np.random.normal(0, 2, len(df)), 10, 30)
smt_data['PickPlace_Time'] = np.clip(df['WorkerProductivity'] * 0.3 + np.random.normal(0, 3, len(df)), 25, 50)
smt_data['Reflow_Time'] = np.clip(df['EnergyConsumption'] * 0.001 + np.random.normal(0, 1.5, len(df)), 20, 35)
smt_data['Inspection_Time'] = np.clip(df['QualityScore'] * 0.15 + np.random.normal(0, 1, len(df)), 5, 15)

# Calculate total time
smt_data['Total_Time'] = smt_data['Printer_Time'] + smt_data['PickPlace_Time'] + smt_data['Reflow_Time'] + smt_data['Inspection_Time']

# Map other relevant columns
smt_data['Machine_Status'] = np.where(df['DefectStatus'] == 1, 'Major Delay',
                                     np.where(df['DowntimePercentage'] > 2, 'Minor Delay', 'Normal'))

smt_data['Operator_Experience'] = np.clip((df['WorkerProductivity'] / 10).astype(int), 1, 5)
smt_data['Temperature'] = np.clip(df['EnergyConsumption'] * 0.01 + np.random.normal(20, 5, len(df)), 15, 35).astype(int)
smt_data['Shift'] = np.random.choice(['Morning', 'Afternoon', 'Evening', 'Night'], len(df))

# Calculate efficiency (assuming ideal time is 75 seconds)
smt_data['Efficiency'] = 75 / smt_data['Total_Time']

# Add some realistic defect rates and quality scores
smt_data['Defect_Rate'] = df['DefectRate']
smt_data['Quality_Score'] = df['QualityScore']
smt_data['Maintenance_Hours'] = df['MaintenanceHours']
smt_data['Downtime_Percentage'] = df['DowntimePercentage']

# Save the SMT dataset
smt_data.to_csv('smt_real_world_dataset.csv', index=False)

print(f"Created SMT dataset with {len(smt_data)} records")
print("Columns:", list(smt_data.columns))
print("\nSample data:")
print(smt_data.head())