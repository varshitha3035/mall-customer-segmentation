
import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import silhouette_score, adjusted_rand_score


# ==========================================
# 1. LOAD AND INSPECT DATASET
# ==========================================

os.makedirs("outputs", exist_ok=True)

df = pd.read_csv("data/Mall_Customers.csv")

print("\nCUSTOMER SEGMENTATION - DATASET INSPECTION")
print("-" * 45)

print("Dataset shape:", df.shape)
print("\nFirst five records:\n", df.head())
print("\nColumn names:", df.columns.tolist())
print("\nData types:\n", df.dtypes)
print("\nMissing values:\n", df.isnull().sum())
print("\nDuplicate records:", df.duplicated().sum())

print("\nOriginal cluster distribution:")
print(df["Cluster"].value_counts().sort_index())


# ==========================================
# 2. FEATURE SELECTION AND SCALING
# ==========================================

features = ["Age", "Annual_Income", "Spending_Score"]
X = df[features]

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

print("\nSelected features:", features)
print("Feature scaling completed!")


# ==========================================
# 3. ELBOW METHOD
# ==========================================

inertia_values = []
k_values = range(1, 11)

for k in k_values:
    model = KMeans(
        n_clusters=k,
        random_state=42,
        n_init=10
    )
    model.fit(X_scaled)
    inertia_values.append(model.inertia_)

plt.figure(figsize=(8, 5))
plt.plot(list(k_values), inertia_values, marker="o")

plt.title("Elbow Method for Optimal Number of Clusters")
plt.xlabel("Number of Clusters (K)")
plt.ylabel("Inertia (WCSS)")
plt.xticks(list(k_values))
plt.grid(True)
plt.tight_layout()

plt.savefig("outputs/elbow_method.png", dpi=300)
plt.show()
plt.close()


# ==========================================
# 4. SILHOUETTE SCORE ANALYSIS
# ==========================================

print("\nSILHOUETTE SCORE ANALYSIS")
print("-" * 35)

for k in range(2, 7):
    model = KMeans(
        n_clusters=k,
        random_state=42,
        n_init=10
    )

    labels = model.fit_predict(X_scaled)
    score = silhouette_score(X_scaled, labels)

    print(f"K = {k}, Silhouette Score = {score:.4f}")


# ==========================================
# 5. CLUSTER SIZE COMPARISON
# ==========================================

print("\nCLUSTER SIZE COMPARISON")
print("-" * 35)

for k in [4, 5, 6]:
    model = KMeans(
        n_clusters=k,
        random_state=42,
        n_init=10
    )

    labels = model.fit_predict(X_scaled)

    print(f"\nFor K = {k}:")
    print(pd.Series(labels).value_counts().sort_index())


# ==========================================
# 6. FINAL K-MEANS MODEL
# ==========================================

print("\nFINAL K-MEANS CUSTOMER SEGMENTATION")
print("-" * 45)

kmeans = KMeans(
    n_clusters=6,
    random_state=42,
    n_init=10
)

df["New_Cluster"] = kmeans.fit_predict(X_scaled)

final_score = silhouette_score(
    X_scaled,
    df["New_Cluster"]
)

print("Selected number of clusters: 6")
print("Final Silhouette Score:", round(final_score, 4))

print("\nCustomer Distribution:")
print(df["New_Cluster"].value_counts().sort_index())


# ==========================================
# 7. CUSTOMER SEGMENT SUMMARY
# ==========================================

cluster_summary = df.groupby("New_Cluster").agg(
    Customer_Count=("Customer_ID", "count"),
    Average_Age=("Age", "mean"),
    Average_Income=("Annual_Income", "mean"),
    Average_Spending=("Spending_Score", "mean")
).round(2)

print("\nCUSTOMER SEGMENT SUMMARY")
print(cluster_summary)

df.to_csv(
    "outputs/Mall_Customers_Clustered.csv",
    index=False
)

cluster_summary.to_csv(
    "outputs/Cluster_Summary.csv"
)


# ==========================================
# 8. ORIGINAL VS NEW CLUSTER COMPARISON
# ==========================================

ari_score = adjusted_rand_score(
    df["Cluster"],
    df["New_Cluster"]
)

print("\nOLD VS NEW CLUSTER COMPARISON")
print("-" * 35)

print("Adjusted Rand Index:", round(ari_score, 4))

print("\nCluster Comparison Table:")
print(pd.crosstab(df["Cluster"], df["New_Cluster"]))


# ==========================================
# 9. CUSTOMER SEGMENT VISUALIZATION
# ==========================================

plt.figure(figsize=(10, 6))

plt.scatter(
    df["Annual_Income"],
    df["Spending_Score"],
    c=df["New_Cluster"],
    cmap="viridis",
    s=70
)

plt.title("Mall Customer Segmentation using K-Means")
plt.xlabel("Annual Income")
plt.ylabel("Spending Score")
plt.colorbar(label="Customer Cluster")
plt.grid(alpha=0.3)
plt.tight_layout()

plt.savefig(
    "outputs/customer_segmentation.png",
    dpi=300
)

plt.show()
plt.close()


# ==========================================
# 10. COMPLETION
# ==========================================

print("\nPROJECT EXECUTION COMPLETED!")
print("Generated files:")
print("- Mall_Customers_Clustered.csv")
print("- Cluster_Summary.csv")
print("- elbow_method.png")
print("- customer_segmentation.png")
