
import numpy as np
import pandas as pd
from scipy.signal import butter, filtfilt, find_peaks


def sampling_frequency(t):
    
    dt = np.mean(np.diff(t))
    return dt, 1 / dt


def lowpass_filter(signal, fs, fc=3, order=4):
 
    b, a = butter(order, fc / (fs / 2), btype="low")
    return filtfilt(b, a, signal)


def count_steps_peaks(filtered, fs, min_step_interval=0.3):
   
    peaks, _ = find_peaks(filtered, distance=fs * min_step_interval)
    return len(peaks), peaks


def fourier_analysis(filtered, dt):
    
    N = len(filtered)
    fft = np.fft.fft(filtered)
    freq = np.fft.fftfreq(N, dt)
    positive = freq > 0
    return freq[positive], np.abs(fft[positive])


def step_count(df, acc_col= 'acc', time_col = 'Time'):
  
    signal = df[acc_col]
    t = df[time_col] 
    N = len(signal) 
    dt = np.max(t)/N 

    #Fourier-analysis
    fourier = np.fft.fft(signal,N) 
    psd = fourier*np.conj(fourier)/N 
    freq = np.fft.fftfreq(N,dt)
    L = np.arange(1,int(N/2)) 
    f_max = freq[L][psd[L] == np.max(psd[L])][0]
    #T = 1/f_max #Askeleeseen kuluva aika, eli jaksonaika (oletettaen, että dominoiva taajuus on askeltaajuus)
    steps =  f_max*np.max(t)
    return steps


def power_spectral_density(filtered, fs):
   
    N = len(filtered)
    fourier = np.fft.fft(filtered, N)
    psd = fourier * np.conj(fourier) / N
    freq = np.fft.fftfreq(N, 1 / fs)
    L = np.arange(1, int(N / 2)) 
    return freq[L], psd[L].real

def haversine(lat1, lon1, lat2, lon2):
    
    R = 6371000  # Earth radius (m)

    lat1, lon1, lat2, lon2 = map(np.radians, (lat1, lon1, lat2, lon2))
    dlat = lat2 - lat1
    dlon = lon2 - lon1

    a = np.sin(dlat / 2) ** 2 + np.cos(lat1) * np.cos(lat2) * np.sin(dlon / 2) ** 2
    c = 2 * np.arctan2(np.sqrt(a), np.sqrt(1 - a))
    return R * c


def add_distance_velocity(df, lat_col='latitude', lon_col='longitude', time_col='timestamp'):
   

    df = df.copy()
    df = df.sort_values(time_col)
    R = 6371000
    # Convert degrees to radians
    lat = np.radians(df[lat_col])
    lon = np.radians(df[lon_col])

    lat_prev = lat.shift(1)
    lon_prev = lon.shift(1)
    
    dlat = lat - lat_prev
    dlon = lon - lon_prev
    a = np.sin(dlat / 2)**2 + np.cos(lat_prev) * np.cos(lat) * np.sin(dlon / 2)**2
    c = 2 * np.arctan2(np.sqrt(a), np.sqrt(1 - a))
    distance = R * c  # meters
    df['distance_m'] = distance
    df['total_distance'] = np.cumsum(distance)
    # Time difference in seconds
    time_diff = df[time_col].diff()
    
    df['velocity_mps'] = df['distance_m'] / time_diff

    threshold = 5 * df['velocity_mps'].std()
    df.loc[df['velocity_mps'] > threshold,'velocity_mps'] = np.nan
    return df


def analyze(df_acc, df_gps, axis="Z (m/s^2)", fc=5):

    t = df_acc["Time (s)"]
    _, fs = sampling_frequency(t)
    filtered = lowpass_filter(df_acc[axis], fs, fc=fc)

    steps_peak, peaks = count_steps_peaks(filtered, fs)
    steps_fft = step_count(
        pd.DataFrame({"acc": filtered, "Time": t}), acc_col="acc", time_col="Time"
    )
    dominant_freq = steps_fft / np.max(t)  # step_count uses steps = f_max * max(t)

    df_gps = add_distance_velocity(
        df_gps, lat_col="Latitude (°)", lon_col="Longitude (°)", time_col="Time (s)"
    )
    total_distance = df_gps["distance_m"].sum()  # m
    total_time = df_gps["Time (s)"].max() - df_gps["Time (s)"].min()  # s
    avg_speed = total_distance / total_time if total_time else 0.0
    step_length = total_distance / steps_peak if steps_peak else 0.0

    results = {
        "fs": fs,
        "steps_peak": steps_peak,
        "peaks": peaks,
        "steps_fft": steps_fft,
        "dominant_freq": dominant_freq,
        "avg_speed": avg_speed,
        "step_length": step_length,
    }
    return results, df_gps, filtered

