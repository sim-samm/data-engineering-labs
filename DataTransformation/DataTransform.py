import pandas as pd
import argparse

#Pars Arguments
parser = argparse.ArgumentParser()
parser.add_argument('filename', type=str, help='Input filename') 
args = parser.parse_args()

#Read Selected columns
FILENAME = args.filename
usecols = ['EVENT_NO_TRIP', 'OPD_DATE', 'VEHICLE_ID', 'METERS', 'ACT_TIME', 'GPS_LONGITUDE', 'GPS_LATITUDE']
df = pd.read_csv(FILENAME, usecols=usecols)

#Create Timestamp Column
def convert_time(row):
    date = pd.to_datetime(row['OPD_DATE'], format='%d%b%Y:%H:%M:%S')
    delta = pd.Timedelta(row['ACT_TIME'], unit='seconds')
    return date + delta
df['TIMESTAMP'] = df.apply(convert_time, axis='columns') 
df.drop(['OPD_DATE','ACT_TIME'], axis='columns', inplace=True) 

#Create Category from Multiple Trips
df['EVENT_NO_TRIP'] = df['EVENT_NO_TRIP'].astype('category')

# Create Speed Column
df['dMETERS'] = df.groupby('EVENT_NO_TRIP', observed=True)['METERS'].diff()
df['dTIMESTAMP'] = df.groupby('EVENT_NO_TRIP', observed=True)['TIMESTAMP'].diff().dt.total_seconds()
df['SPEED'] = df.apply(lambda row: row['dMETERS'] / row['dTIMESTAMP'], axis='columns')

# Print Result
trip_stats = df.groupby('EVENT_NO_TRIP', observed=True)['SPEED'].agg(['max', 'min', 'mean', 'median'])

# Compute per-trip speed stats
print("\n=== 🚦 Per-Trip Speed Stats ===")
for trip_id, row in trip_stats.iterrows():
    print(f"🚍 Trip {trip_id}:")
    print(f"   🏎️  Max Speed: {row['max']:.2f} m/s")
    print(f"   🐌 Min Speed: {row['min']:.2f} m/s")
    print(f"   🎯 Med Speed: {row['median']:.2f} m/s")
    print(f"   📊 Avg Speed: {row['mean']:.2f} m/s\n")

# Print Overall Results
print("<-------------------------------------------->\n" * 2)

print(f" 🗂️  Overall Stats for File: {FILENAME}")
print(f"   🏎️  Max Speed: {df['SPEED'].max():.2f} m/s")
print(f"   🐌 Min Speed: {df['SPEED'].min():.2f} m/s")
print(f"   🎯 Med Speed: {df['SPEED'].median():.2f} m/s")
print(f"   📊 Avg Speed: {df['SPEED'].mean():.2f} m/s\n")

# Locate rows for max, min, and median speeds
max_row = df.loc[df['SPEED'].idxmax()]
min_row = df.loc[df['SPEED'].idxmin()]

# Print Geolocation Information
print(f"🗂️  Geolocation Data for File: {FILENAME}")
print(f"   🏎️  Max Speed: {max_row['SPEED']:.2f} m/s")
print(f"      📍 Location: ({max_row['GPS_LATITUDE']}, {max_row['GPS_LONGITUDE']})")
print(f"      🕒 Timestamp: {max_row['TIMESTAMP']}")

print(f"   🐌 Min Speed: {min_row['SPEED']:.2f} m/s")
print(f"      📍 Location: ({min_row['GPS_LATITUDE']}, {min_row['GPS_LONGITUDE']})")
print(f"      🕒 Timestamp: {min_row['TIMESTAMP']}")
