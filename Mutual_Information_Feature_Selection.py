
import pandas as pd
import numpy as np
from pathlib import Path
from sklearn.feature_selection import mutual_info_regression

# ==================================================
# 1. Configuration | تنظیمات
# ==================================================

INPUT_FILE = r"C:\Users\saleh\Desktop\Spectroscopy\mangos.xlsx"

# Selection mode: "top_k" or "threshold"
SELECTION_MODE = "top_k"

# Number of features to select
TOP_K = 20

# Minimum mutual information score
MI_THRESHOLD = 0.05

# Number of nearest neighbors
N_NEIGHBORS = 3

# Random state for reproducibility
RANDOM_STATE = 42

# Continuous spectral features
DISCRETE_FEATURES = False

# Output file
OUTPUT_FILE = str(
    Path(INPUT_FILE).parent /
    "Mutual_Information_Feature_Selection.xlsx"
)

# ==================================================
# 2. Load data | بارگذاری داده‌ها
# ==================================================

df = pd.read_excel(INPUT_FILE)

if df.shape[1] < 3:
    raise ValueError("At least 3 columns are required.")

# First column: Sample name
sample_names = df.iloc[:, 0]

# Last column: Response variable
y = pd.to_numeric(df.iloc[:, -1], errors="coerce")

# Middle columns: Spectral features
X = df.iloc[:, 1:-1].apply(
    pd.to_numeric, errors="coerce"
)

# Remove rows with missing response
valid_rows = y.notna()

X = X.loc[valid_rows].copy()
y = y.loc[valid_rows].copy()
sample_names = sample_names.loc[valid_rows].copy()

# ==================================================
# 3. Data preprocessing
# ==================================================

# Remove features with all missing values
X = X.dropna(axis=1, how="all")

# Replace missing values with feature median
X = X.fillna(X.median())

# Remove constant features
X = X.loc[:, X.nunique() > 1]

if X.empty:
    raise ValueError("No valid spectral features found.")

if len(X) < 4:
    raise ValueError("Insufficient valid samples.")

# ==================================================
# 4. Mutual Information calculation
# ==================================================

mi_scores = mutual_info_regression(
    X,
    y,
    discrete_features=DISCRETE_FEATURES,
    n_neighbors=N_NEIGHBORS,
    random_state=RANDOM_STATE
)

ranking = pd.DataFrame({
    "Feature": X.columns,
    "MI_Score": mi_scores
})

# Rank features by mutual information
ranking = ranking.sort_values(
    by="MI_Score",
    ascending=False
).reset_index(drop=True)

ranking.insert(
    0, "Rank", range(1, len(ranking) + 1)
)

# ==================================================
# 5. Feature selection
# ==================================================

if SELECTION_MODE == "top_k":

    selected = ranking.head(TOP_K)

elif SELECTION_MODE == "threshold":

    selected = ranking[
        ranking["MI_Score"] >= MI_THRESHOLD
    ]

else:
    raise ValueError(
        "SELECTION_MODE must be 'top_k' or 'threshold'."
    )

if selected.empty:
    raise ValueError("No features passed the selection criteria.")

selected_features = selected["Feature"].tolist()

# ==================================================
# 6. Prepare selected dataset
# ==================================================

selected_data = pd.concat(
    [
        sample_names.rename("Sample"),
        X[selected_features],
        y.rename("Response")
    ],
    axis=1
)

# ==================================================
# 7. Export results
# ==================================================

with pd.ExcelWriter(
    OUTPUT_FILE, engine="openpyxl"
) as writer:

    ranking.to_excel(
        writer,
        sheet_name="Feature_Ranking",
        index=False
    )

    selected.to_excel(
        writer,
        sheet_name="Selected_Features",
        index=False
    )

    selected_data.to_excel(
        writer,
        sheet_name="Selected_Data",
        index=False
    )

# ==================================================
# 8. Display results
# ==================================================

print("Mutual Information selection completed.")
print(f"Total features: {X.shape[1]}")
print(f"Selected features: {len(selected_features)}")
print(f"Output file: {OUTPUT_FILE}")
