import pandas as pd
import argparse

parser = argparse.ArgumentParser()
parser.add_argument('filename', type=str, help='Input filename') 
args = parser.parse_args()

FILENAME = args.filename

# Step 1
# df = pd.read_csv('bc_trip259172515_230215.csv')
# print(len(df))

# Step 2
# df.drop(['EVENT_NO_STOP','GPS_SATELLITES', 'GPS_HDOP'], axis='columns', inplace=True) 
usecols = ['EVENT_NO_TRIP', 'OPD_DATE', 'VEHICLE_ID', 'METERS', 'ACT_TIME', 'GPS_LONGITUDE', 'GPS_LATITUDE']
df = pd.read_csv(FILENAME, usecols=usecols)

# Step 3
def convert_time(row):
    date = pd.to_datetime(row['OPD_DATE'], format='%d%b%Y:%H:%M:%S')
    delta = pd.Timedelta(row['ACT_TIME'], unit='seconds')
    return date + delta

df['TIMESTAMP'] = df.apply(convert_time, axis='columns') 
df.drop(['OPD_DATE','ACT_TIME'], axis='columns', inplace=True) 

# Step 4
df['dMETERS'] = df['METERS'].diff()
df['dTIMESTAMP'] = df['TIMESTAMP'].diff().dt.total_seconds()
df['SPEED'] = df.apply(lambda row: row['dMETERS'] / row['dTIMESTAMP'], axis='columns')
print(f"Max Speed: {df['SPEED'].max()}")
print(f"Min Speed: {df['SPEED'].min()}")
print(f"Average Speed: {df['SPEED'].mean()}")
