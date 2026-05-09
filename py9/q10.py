import pandas as pd
import numpy as np
from scipy.stats import zscore
from sklearn.ensemble import IsolationForest
from sklearn.neighbors import LocalOutlierFactor

df = pd.read_csv("esports_player_performance_tournament_analytics.csv")

# Select numeric columns only
num_df = df.select_dtypes(include=['int64','float64'])

# ----------------------------
# 1️⃣ Z-Score Method
# ----------------------------
z_scores = np.abs(zscore(num_df))
outliers_z = (z_scores > 3).any(axis=1)

print("Z-Score Outliers:", np.sum(outliers_z))

# ----------------------------
# 2️⃣ Isolation Forest
# ----------------------------
iso = IsolationForest(contamination=0.05, random_state=0)
iso_preds = iso.fit_predict(num_df)

print("Isolation Forest Outliers:", np.sum(iso_preds == -1))

# ----------------------------
# 3️⃣ Local Outlier Factor
# ----------------------------
lof = LocalOutlierFactor(n_neighbors=20, contamination=0.05)
lof_preds = lof.fit_predict(num_df)

print("LOF Outliers:", np.sum(lof_preds == -1))