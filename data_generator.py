import pandas as pd
import numpy as np
import os
from pathlib import Path

BASE_DIR = Path(__file__).parent

def generate_groundwater_data():
    np.random.seed(42)
    
    districts_info = [
        ("Chennai", 13.0827, 80.2707, 115.0, -12.5, 0.45, 8.5),
        ("Coimbatore", 11.0168, 76.9558, 95.0, -8.0, 0.38, 12.2),
        ("Madurai", 9.9252, 78.1198, 88.0, -5.0, 0.32, 10.4),
        ("Salem", 11.6643, 78.1460, 105.0, -15.0, 0.42, 14.1),
        ("Tiruchirappalli", 10.7905, 78.7047, 78.0, -2.0, 0.25, 9.1),
        ("Thanjavur", 10.7870, 79.1378, 58.0, 5.0, 0.12, 6.3),
        ("Erode", 11.3410, 77.7172, 92.0, -10.0, 0.35, 11.8),
        ("Tirunelveli", 8.7139, 77.7567, 74.0, -4.0, 0.22, 8.8),
        ("Vellore", 12.9165, 79.1325, 112.0, -18.0, 0.48, 15.2),
        ("Kanchipuram", 12.8342, 79.7036, 82.0, -6.0, 0.28, 7.9),
        ("Dindigul", 10.3673, 77.9803, 98.0, -12.0, 0.40, 13.5),
        ("Cuddalore", 11.7480, 79.7714, 62.0, 2.0, 0.15, 6.8),
        ("Villupuram", 11.9401, 79.4861, 85.0, -7.0, 0.30, 9.8),
        ("Tiruppur", 11.1085, 77.3411, 108.0, -16.0, 0.44, 14.8),
        ("Karur", 10.9601, 78.0766, 89.0, -9.0, 0.34, 11.1),
        ("Namakkal", 11.2189, 78.1674, 102.0, -14.0, 0.41, 13.9),
        ("Dharmapuri", 12.1211, 78.1582, 110.0, -17.0, 0.46, 16.0),
        ("Krishnagiri", 12.5186, 78.2137, 104.0, -13.0, 0.43, 14.5),
        ("Ramanathapuram", 9.3639, 78.8394, 68.0, -3.0, 0.20, 7.2),
        ("Nagapattinam", 10.7672, 79.8449, 54.0, 8.0, 0.10, 5.5),
        ("Kanyakumari", 8.0883, 77.5385, 48.0, 12.0, 0.08, 4.2),
        ("Perambalur", 11.2333, 78.8833, 91.0, -11.0, 0.36, 12.0),
        ("Pudukkottai", 10.3833, 78.8000, 72.0, -2.0, 0.21, 8.0),
        ("Sivaganga", 9.8433, 78.4800, 76.0, -4.0, 0.24, 8.4),
        ("Theni", 10.0104, 77.4768, 84.0, -6.0, 0.29, 9.5),
        ("Nilgiris", 11.4916, 76.7337, 42.0, 15.0, 0.05, 3.8),
        ("Ariyalur", 11.1401, 79.0786, 66.0, 1.0, 0.18, 7.0),
        ("Tenkasi", 8.9594, 77.3146, 70.0, -1.0, 0.19, 7.8),
        ("Chengalpattu", 12.6939, 79.9757, 79.0, -5.0, 0.26, 8.1),
        ("Ranipet", 12.9279, 79.3328, 106.0, -15.0, 0.43, 14.2),
        ("Tirupathur", 12.4966, 78.5678, 103.0, -13.0, 0.41, 13.8),
        ("Kallakurichi", 11.7384, 78.9639, 87.0, -8.0, 0.31, 10.2),
        ("Tiruvallur", 13.1432, 79.9088, 96.0, -9.0, 0.39, 11.5),
        ("Tiruvarur", 10.7725, 79.6365, 60.0, 4.0, 0.14, 6.5),
        ("Thoothukudi", 8.7642, 78.1348, 75.0, -3.0, 0.23, 8.2),
        ("Tiruvannamalai", 12.2253, 79.0747, 101.0, -14.0, 0.42, 13.7),
        ("Mayiladuthurai", 11.1018, 79.6522, 56.0, 6.0, 0.11, 5.8),
        ("Virudhunagar", 9.5872, 77.9624, 90.0, -8.0, 0.35, 10.8)
    ]

    records = []
    years = list(range(2018, 2027))
    seasons = ["Pre-Monsoon (May)", "Post-Monsoon (Nov)"]

    for dname, lat, lon, base_ext, base_rain_def, base_trend, base_depth in districts_info:
        current_depth = base_depth
        for yr in years:
            for s_idx, season in enumerate(seasons):
                # Add realistic yearly & seasonal variations
                year_offset = (yr - 2018) * 0.15
                ext_noise = np.random.normal(0, 3.0)
                rain_noise = np.random.normal(0, 5.0)
                
                ext_stage = max(35.0, min(160.0, base_ext + year_offset * 1.5 + ext_noise))
                rain_def = base_rain_def + np.random.normal(0, 4.0)
                trend_slope = base_trend + (ext_stage - 80) * 0.003
                
                # Seasonal effect: Pre-monsoon water depth is deeper (+2 to +4m) than Post-monsoon
                seasonal_delta = 3.2 if s_idx == 0 else 0.0
                
                # Hydrogeological depth formula incorporating extraction & rainfall
                depth = base_depth + (yr - 2018) * trend_slope + (ext_stage - 70) * 0.08 + (rain_def * -0.06) + seasonal_delta + np.random.normal(0, 0.5)
                depth = max(2.0, round(depth, 2))
                
                # Criticality classification according to CGWB guidelines
                if ext_stage < 70.0:
                    status = "Safe"
                elif ext_stage <= 90.0:
                    status = "Semi-Critical"
                else:
                    status = "Critical"

                records.append({
                    "district": dname,
                    "latitude": lat,
                    "longitude": lon,
                    "year": yr,
                    "season": season,
                    "stage_of_extraction_pct": round(ext_stage, 2),
                    "annual_rainfall_mm": round(max(400, 950 - rain_def * 8 + np.random.normal(0, 30)), 1),
                    "rainfall_deficit_pct": round(rain_def, 2),
                    "multi_year_trend_slope": round(trend_slope, 3),
                    "prev_year_depth_mbgl": round(depth - trend_slope - np.random.normal(0, 0.2), 2),
                    "target_water_depth_mbgl": depth,
                    "criticality_status": status
                })

    df = pd.DataFrame(records)
    csv_path = BASE_DIR / "data" / "groundwater_tn_dataset.csv"
    csv_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(csv_path, index=False)
    print(f"Generated dataset with {len(df)} records saved at: {csv_path}")
    return df

if __name__ == "__main__":
    generate_groundwater_data()
