# Mall Customer Segmentation & Business Insights

## Project Overview
This project uses Machine Learning to segment mall customers based on their age, annual income and spending score. K-Means clustering is used to identify customer groups and generate business insights. The results are visualized using Python and Power BI.

## Objectives
- Analyze customer demographic and spending data.
- Identify customer groups using K-Means clustering.
- Determine a suitable number of clusters.
- Understand customer purchasing patterns.
- Provide business recommendations for targeted marketing.

## Technologies Used
- Python 3.12
- Pandas and NumPy
- Matplotlib and Seaborn
- Scikit-learn
- Power BI
- Visual Studio Code

## Machine Learning Methodology
1. Dataset inspection and quality checks.
2. Feature selection: Age, Annual Income and Spending Score.
3. Feature standardization using StandardScaler.
4. Optimal cluster analysis using the Elbow Method.
5. Cluster quality evaluation using Silhouette Score.
6. Customer segmentation using K-Means with six clusters.
7. Cluster profiling and business interpretation.

## Model Evaluation
- Selected number of clusters: 6
- Silhouette Score: 0.4274
- Adjusted Rand Index against the original cluster labels: 0.9893

## Customer Segments
| Cluster | Customer Profile |
|---|---|
| 0 | Young, low-income, high-spending customers |
| 1 | Mature customers with average income and spending |
| 2 | High-income, high-spending customers |
| 3 | Young customers with average income and spending |
| 4 | High-income, low-spending customers |
| 5 | Low-income, low-spending customers |

## Power BI Dashboard
The dashboard contains:
- Customer Overview
- Cluster Insights
- Extracted Customer Data

It presents customer demographics, spending patterns, cluster distributions, segment profiles and business recommendations.

## Project Structure
```text
Mall_Customer_Segmentation/
├── data/
│   └── Mall_Customers.csv
├── outputs/
│   ├── Mall_Customers_Clustered.csv
│   ├── Cluster_Summary.csv
│   ├── elbow_method.png
│   └── customer_segmentation.png
├── PowerBI/
│   └── Mall_Customer_Dashboard.pbix
├── customer_segmentation.py
├── requirements.txt
└── README.md
```

## How to Run

1. Clone or download the project.
2. Create a virtual environment:

   `py -3.12 -m venv .venv`

3. Activate it in PowerShell:

   `.\.venv\Scripts\Activate.ps1`

4. Install dependencies:

   `python -m pip install -r requirements.txt`

5. Run the Python script:

   `python customer_segmentation.py`

Generated CSV files and visualizations are saved in the outputs folder.

## Business Applications
The identified customer groups can help retail businesses:
- Design targeted marketing campaigns.
- Improve customer retention.
- Offer personalized promotions.
- Identify high-value customers.
- Develop suitable pricing and product strategies.

## Conclusion
The project demonstrates how K-Means clustering can be used to understand customer behavior and support data-driven marketing decisions. Python performs the segmentation, while Power BI communicates the results through an interactive dashboard.