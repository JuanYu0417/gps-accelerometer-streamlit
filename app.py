import streamlit as st
import pandas as pd
import folium 
from streamlit_folium import st_folium
from sensor_data_module import (analyze,)

acc_url = "https://raw.githubusercontent.com/JuanYu0417/gps-accelerometer-streamlit/main/Data/Linear%20Accelerometer.csv"
gps_url = "https://raw.githubusercontent.com/JuanYu0417/gps-accelerometer-streamlit/main/Data/Location.csv"

df_acc = pd.read_csv(acc_url)

df_gps = pd.read_csv(gps_url)

results, df_gps, filtered = analyze(df_acc, df_gps)

st.title('My journey analyzer')

#Print values
st.write("Keskinopeus on :", df_gps['Speed (m/s)'].mean(),'m/s' )
st.write("Kokonaismatka on :", df_gps['Distance (km)'].max(),'km' )
st.write("Steppien määrä on :", results['steps_peak'] )
st.write("keskiaskeleen pituus on :", results['step_length'],'m' )   
st.write("Askemäärä FFT-menetelmällä on :", results['steps_fft'] )

#draw line plot
st.line_chart(df_gps, x = 'Time (s)', y = 'Distance (km)', y_label = 'Distance (km)',x_label = 'Time(s)')

#Create a map where the center is at start_lat start_long and zoom level is defined
start_lat = df_gps['Latitude (°)'].mean()
start_long = df_gps['Longitude (°)'].mean()
map = folium.Map(location = [start_lat,start_long], zoom_start = 14)

#Draw the map
folium.PolyLine(df_gps[['Latitude (°)','Longitude (°)']], color = 'blue', weight = 3.5, opacity = 1).add_to(map)



#Define map dimensions and show the map
st_map = st_folium(map, width=900, height=650)