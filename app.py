import streamlit as st
import pandas as pd
import folium 
from streamlit_folium import st_folium
import matplotlib.pyplot as plt
from sensor_data_module import (analyze,power_spectral_density, )

acc_url = "https://raw.githubusercontent.com/JuanYu0417/gps-accelerometer-streamlit/main/Data/Linear%20Accelerometer.csv"
gps_url = "https://raw.githubusercontent.com/JuanYu0417/gps-accelerometer-streamlit/main/Data/Location.csv"

df_acc = pd.read_csv(acc_url)

df_gps = pd.read_csv(gps_url)

results, df_gps, filtered = analyze(df_acc, df_gps)

st.title('My journey analyzer')

#Print values
st.write("Average speed:", f"{results['avg_speed']:.2f}", 'm/s')
st.write("Total distance:", f"{df_gps['total_distance'].max() / 1000:.2f}", 'km')
st.write("Step count (peak detection):", results['steps_peak'])
st.write("Average step length:", f"{results['step_length']:.2f}", 'm')
st.write("Step count (FFT):", f"{results['steps_fft']:.0f}")

#draw line plot
st.subheader('Distance over time')
st.line_chart(df_gps, x = 'Time (s)', y = 'total_distance', y_label = 'Distance (m)',x_label = 'Time(s)')

#draw filtered acceleration plot with detected steps
st.subheader('Filtered acceleration')
t_acc = df_acc['Time (s)'].to_numpy()
peaks = results['peaks']
fig_acc, ax_acc = plt.subplots(figsize=(8, 4))
ax_acc.plot(t_acc, filtered, linewidth=1, label='Filtered Z acceleration')
ax_acc.plot(t_acc[peaks], filtered[peaks], 'o', color='red', markersize=3,
            label=f"Detected steps ({results['steps_peak']})")
ax_acc.set_xlabel('Time (s)')
ax_acc.set_ylabel('Acceleration (m/s²)')
ax_acc.grid(True, alpha=0.3)
ax_acc.legend()
st.pyplot(fig_acc)

#draw power spectral density plot
f, psd = power_spectral_density(filtered, results['fs'])
fig, ax = plt.subplots(figsize=(8, 4))
ax.plot(f, psd)
ax.axvline(results['dominant_freq'], color='red', linestyle='--',
           label=f"Dominant frequency {results['dominant_freq']:.2f} Hz")
ax.set_xlim(0, 5)
ax.set_xlabel('Frequency (Hz)')
ax.set_ylabel('PSD ((m/s²)²/Hz)')
ax.set_title('Power spectral density of filtered acceleration')
ax.grid(True, alpha=0.3)
ax.legend()
st.pyplot(fig)

#Create a map where the center is at start_lat start_long and zoom level is defined
start_lat = df_gps['Latitude (°)'].mean()
start_long = df_gps['Longitude (°)'].mean()
map = folium.Map(location = [start_lat,start_long], zoom_start = 14)

#Draw the map
folium.PolyLine(df_gps[['Latitude (°)','Longitude (°)']], color = 'blue', weight = 3.5, opacity = 1).add_to(map)



#Define map dimensions and show the map
st.subheader('Route map')
st_map = st_folium(map, width=900, height=650)