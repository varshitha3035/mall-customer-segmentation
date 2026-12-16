# Mall Customer Segmentation & Business Insights

## Project Overview
This project uses **K-Means clustering** to segment mall customers based on their age, annual income, and spending score. The objective is to identify customer groups and generate business insights that can support targeted marketing strategies.

## Technologies Used
- Python
- Pandas and NumPy
- Scikit-learn
- Matplotlib
- Power BI

## Dataset
- 200 customer records
- Features: Age, Annual Income, Spending Score
- Additional attributes: Customer ID and Gender

## Methodology
1. Loaded and inspected the customer dataset.
2. Selected Age, Annual Income, and Spending Score as clustering features.
3. Applied StandardScaler for feature scaling.
4. Evaluated cluster counts using the Elbow Method and Silhouette Score.
5. Trained a K-Means model with 6 clusters.
6. Compared the generated clusters with the existing cluster labels using Adjusted Rand Index.
7. Generated cluster summaries and visualizations.
8. Built an interactive Power BI dashboard to present customer segments and business recommendations.

## Model Results
- Number of clusters used: 6
- Silhouette Score: 0.4274
- Adjusted Rand Index (comparison with existing labels): 0.9893
- Total customers analyzed: 200

*Note: Cluster labels are identifiers, not rankings. The Adjusted Rand Index measures similarity between two sets of cluster assignments; it is not model accuracy.*

## Customer Segments

| Segment | Customer Profile |
|---|---|
| 0 | Young, low-income, high-spending customers |
| 1 | Mature customers with average income and spending |
| 2 | High-income, high-spending customers |
| 3 | Young customers with average income and spending |
| 4 | High-income, low-spending customers |
| 5 | Low-income, low-spending customers |

## Power BI Dashboard
The Power BI dashboard includes:
- Customer overview and key performance indicators
- Customer distribution by age and gender
- Income versus spending analysis
- Cluster-level customer insights
- Business recommendations for each segment

The Power BI file is available in the `PowerBI` folder.

## Project Structure

```text
Mall_Customer_Segmentation/
│
├── data/
│   └── Mall_Customers.csv
│
├── outputs/
│   ├── Cluster_Summary.csv
│   ├── Mall_Customers_Clustered.csv
│   ├── customer_segmentation.png
│   └── elbow_method.png
│
├── PowerBI/
│   └── Mall_Customer_Segmentation.pbix
│
├── customer_segmentation.py
├── requirements.txt
├── README.md
└── .gitignore
```

## How to Run

1. Clone this repository:

```bash
git clone https://github.com/varshitha3035/mall-customer-segmentation.git
```

2. Navigate to the project folder:

```bash
cd mall-customer-segmentation
```

3. Install the required libraries:

```bash
pip install -r requirements.txt
```

4. Run the Python script:

```bash
python customer_segmentation.py
```

Generated CSV files and visualizations are saved in the `outputs` folder.

## Business Applications
The customer segments can help businesses:
- Design targeted marketing campaigns.
- Improve customer retention.
- Offer personalized promotions.
- Identify high-value customers.
- Develop suitable pricing and product strategies.

## Conclusion
This project demonstrates how K-Means clustering, Python, and Power BI can be combined to analyze customer behavior, identify meaningful customer segments, and support data-driven business decisions.

## Dashboard Preview

### Customer Overview
![Customer Overview](screenshots/customer overview.png)

### Cluster Insights
![Cluster Insights](screenshots/cluster insights.png)