# Methodology Guide: Data Analysis Process

This document outlines the standard operating procedure (SOP) used in the Month 2 portfolios.

## 1. Data Cleaning (Pre-processing)
- **Missing Value Handling**: Imputation with mean/median for numerical columns; mode for categorical.
- **Outlier Detection**: Inter-Quartile Range (IQR) method; trimming outliers > 1.5 * IQR.
- **Normalization**: Scaling data when required for correlation studies.

## 2. Statistical Analysis
- **Descriptive**: Mean, median, mode, and standard deviation.
- **Correlation**: Pearson correlation coefficients to map dependencies (e.g., Attendance vs Grades).
- **Time-Series**: Rolling averages and period-over-period growth calculations.

## 3. Visualization Principles
- **Clarity**: Using high-contrast color palettes (Seaborn "muted").
- **Consistency**: Unified font sizes and label formats across all 5 projects.
- **Effectiveness**:
  - *Time Series*: Line charts.
  - *Comparisons*: Bar/Pie charts.
  - *Distributions*: Boxplots/Histograms.

## 4. Business Insight Generation
- Translating data findings into actionable recommendations (e.g., "Increase stock," "Launch weekend promotions").
- Identifying 'Peak Hours' and 'Top Performers' for resource allocation.
