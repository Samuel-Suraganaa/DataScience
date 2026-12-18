!pip install pooch pandas

import pandas as pd
import urllib.request
header_url = "https://www.ncei.noaa.gov/pub/data/uscrn/products/daily01/HEADERS.txt"

with urllib.request.urlopen(header_url) as response:
    data = response.read().decode("utf-8")

lines = data.split('\n')
headers = lines[1].split(' ')

dframes = []

for year in range(2016, 2019):

    fname = f"CRND0103-{year}-NY_Millbrook_3_W.txt"

    url = (
        f"https://www.ncei.noaa.gov/pub/data/uscrn/"
        f"products/daily01/{year}/{fname}"
    )

    df = pd.read_csv(
        url,
        parse_dates=[1],
        names=headers,
        header=None,
        sep=r'\s+',
        na_values=[-9999.0, -99.0]
    )

    dframes.append(df)

df = pd.concat(dframes)

df = df.set_index('LST_DATE')

print("Weather data downloaded successfully!")

df.head()

%pip install matplotlib numpy
import numpy as np
import matplotlib.pyplot as plt

print("Libraries imported successfully!")

t_daily_min = df.T_DAILY_MIN.values
t_daily_max = df.T_DAILY_MAX.values
t_daily_mean = df.T_DAILY_MEAN.values

p_daily_calc = df.P_DAILY_CALC.values

soil_moisture_5 = df.SOIL_MOISTURE_5_DAILY.values
soil_moisture_10 = df.SOIL_MOISTURE_10_DAILY.values
soil_moisture_20 = df.SOIL_MOISTURE_20_DAILY.values
soil_moisture_50 = df.SOIL_MOISTURE_50_DAILY.values
soil_moisture_100 = df.SOIL_MOISTURE_100_DAILY.values

date = df.index.values

print("All arrays created successfully!")
plt.figure(figsize=(12, 4))
    
plt.plot(date, t_daily_mean,
         color='red',
         label='daily mean')

plt.fill_between(date,
                 t_daily_min,
                 t_daily_max,
                 color='gray',
                 alpha=0.3,
                 label='daily range')

plt.xlabel('Date')
plt.ylabel('Temperature [°C]')

plt.legend()
plt.grid(True)

plt.show()
plt.figure(figsize=(12, 4))

plt.plot(date, p_daily_calc,
         color='steelblue',
         label='daily precipitation')

plt.xlabel('Date')
plt.ylabel('Precipitation [mm/day]')

plt.legend()
plt.grid(True)

plt.show()
plt.figure(figsize=(12, 5))

plt.plot(date, soil_moisture_5, label='5 cm')
plt.plot(date, soil_moisture_10, label='10 cm')
plt.plot(date, soil_moisture_20, label='20 cm')
plt.plot(date, soil_moisture_50, label='50 cm')
plt.plot(date, soil_moisture_100, label='100 cm')

plt.xlabel('Date')
plt.ylabel('Soil Moisture [m³/m³]')

plt.legend()
plt.grid(True)

plt.show()
fig, ax = plt.subplots(3, 1, figsize=(12, 9), sharex=True)

ax[0].plot(date, t_daily_mean, color='red',
           label='daily mean')

ax[0].fill_between(date, t_daily_min, t_daily_max,
                   color='gray', alpha=0.3,
                   label='daily range')

ax[0].set_ylabel('Temperature [°C]')
ax[0].legend()
ax[0].grid(True)

ax[1].plot(date, p_daily_calc, color='steelblue')

ax[1].set_ylabel('Precipitation [mm/day]')
ax[1].grid(True)

ax[2].plot(date, soil_moisture_5, label='5 cm')
ax[2].plot(date, soil_moisture_10, label='10 cm')
ax[2].plot(date, soil_moisture_20, label='20 cm')
ax[2].plot(date, soil_moisture_50, label='50 cm')
ax[2].plot(date, soil_moisture_100, label='100 cm')

ax[2].set_ylabel('Soil Moisture [m³/m³]')
ax[2].set_xlabel('Date')
ax[2].legend()
ax[2].grid(True)

plt.tight_layout()
plt.show()
