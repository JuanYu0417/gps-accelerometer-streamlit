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


## VirVisualization


```bash
python -m pip install streamlit-folium
python -m pip install folium  
```