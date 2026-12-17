# Mutual Information-Based Spectral Feature Selection
A Python implementation of mutual information-based feature selection for spectral data and regression modeling.

# Overview
This project implements Mutual Information (MI) as a filter-based feature selection method for spectral regression applications. The algorithm estimates the mutual information between each spectral wavelength and the response variable independently. Unlike Pearson correlation, mutual information can identify both linear and nonlinear statistical dependencies. Spectral features are ranked according to their estimated mutual information scores, and the most informative wavelengths are selected for subsequent regression modeling.

# Features
- Mutual information estimation using Scikit-learn.
- Detection of linear and nonlinear dependencies.
- Feature ranking based on MI scores.
- Top-K feature selection.
- Threshold-based feature selection.
- Configurable nearest-neighbor estimation.
- Reproducible calculations using a random seed.
- Excel input and output support.
# Input Data Format
The input Excel file must contain:
- First column: Sample identifier.
- Middle columns: Spectral features (wavelengths).
- Last column: Response variable.
# Requirements
Python 3.9 or later.
Install dependencies:
pip install pandas numpy scikit-learn openpyxl

# Configuration
The main parameters are defined at the beginning of the Python script:

- `INPUT_FILE`: Input Excel file path.
- `SELECTION_MODE`: Selection strategy (`top_k` or `threshold`).
- `TOP_K`: Number of selected spectral features.
- `MI_THRESHOLD`: Minimum mutual information score.
- `N_NEIGHBORS`: Number of nearest neighbors used for MI estimation.
- `RANDOM_STATE`: Random seed for reproducibility.
- `DISCRETE_FEATURES`: Specifies whether input features are discrete or continuous.
- `OUTPUT_FILE`: Output Excel file path.

# Selection Strategies

Top-K Selection
Selects a predefined number of wavelengths with the highest mutual information scores.

Threshold-Based Selection
Selects all wavelengths whose mutual information scores meet or exceed the specified threshold.

# Output

The script generates an Excel file containing three worksheets:
- `Feature_Ranking`: Ranked wavelengths and their mutual information scores.
- `Selected_Features`: Selected wavelengths and their corresponding MI scores.
- `Selected_Data`: Sample identifiers, selected spectral features, and response values.

# Validation and Data Leakage
Feature selection and data preprocessing must be performed exclusively on training data within each cross-validation split.
Nested Cross-Validation is recommended to prevent data leakage and obtain an unbiased evaluation of regression performance.
Detailed nested validation procedures are beyond the scope of this standalone implementation.

# Limitations
Mutual information estimation depends on sample size, data distribution, noise, and the number of nearest neighbors.
The method evaluates each feature independently and does not directly account for interactions or redundancy between spectral wavelengths.

# Contribution
Contributions, suggestions, and bug reports are welcome.
If you find an issue or have suggestions for improving the implementation, please open an issue or submit a pull request.

