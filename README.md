# GPS & Accelerometer Streamlit Project

## Check required libraries

```powershell
pip list | findstr "streamlit pandas numpy matplotlib scipy"
```

Output:

```text
matplotlib              3.11.2
matplotlib-inline       0.2.2
numpy                   2.5.4
pandas                  3.1.0
scipy                   1.18.1
```

On macOS or Linux, use `grep` instead of `findstr`:

```bash
pip list | grep -E "streamlit|pandas|numpy|matplotlib|scipy"
```
install streamlit
```bash
pip install streamlit
```
check whether installed Python env:
```bash
python -m streamlit --version
```
Output: Streamlit, version 1.67.0

## Analysis data
1. Load data

2. Explore acceleration data

3. Choose best acceleration component:Z

4. Calculate sampling frequency

5. Filter acceleration signal

6. Step count (Peak Detection)

7. Step count (FFT)

8. PSD analysis

9. GPS route analysis

10. Distance calculation

11. Average speed

12. Step length

13. Route visualization

## Virsualization
```bash
python -m pip install streamlit-folium
python -m pip install folium  
```
## Run
```bash
streamlit run app.py
```

## Peak Detection vs. FFT
Step count was estimated using both Peak Detection and FFT analysis. The methods produced different results: **419** steps and **559** steps .  
Further investigation showed that the walking pace changed during the recording, from slow walking to faster movement near the end. The global FFT assumes a constant cadence and therefore used the dominant high-frequency component for the entire recording, leading to an overestimation. Peak Detection, however, identifies individual step events directly from the filtered acceleration signal and is less sensitive to pace variations.   
In analysis.ipynb, computing steps_fft_windowed with a 10-second non-overlapping window yielded **415** steps, closely matching the Peak Detection count.  
Based on this analysis, the Peak Detection estimate of 423 steps is considered the more accurate result.