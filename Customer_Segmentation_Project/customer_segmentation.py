
import os
os.environ["LOKY_MAX_CPU_COUNT"] = "4"

import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans

# -----------------------------------
# 1. Load the Dataset
# -----------------------------------

df = pd.read_csv("Mall_Customers.csv")

# Remove extra spaces from column names
df.columns = df.columns.str.strip()

print("CUSTOMER SEGMENTATION USING K-MEANS")
print("-----------------------------------")

print("\nFirst 5 Customers:")
print(df.head())

print("\nTotal Customers:", len(df))

# -----------------------------------
# 2. Select Important Features
# -----------------------------------

X = df[["Annual Income (k$)", "Spending Score (1-100)"]]

# -----------------------------------
# 3. Visualize Original Customer Data
# -----------------------------------

plt.figure(figsize=(8, 5))

plt.scatter(
    X["Annual Income (k$)"],
    X["Spending Score (1-100)"],
    color="blue"
)

plt.xlabel("Annual Income (k$)")
plt.ylabel("Spending Score (1-100)")
plt.title("Original Customer Data")

plt.show()

# -----------------------------------
# 4. Apply K-Means Clustering
# -----------------------------------

kmeans = KMeans(
    n_clusters=5,
    random_state=42,
    n_init=10
)

# Train the model
kmeans.fit(X)

# Get cluster labels
y_kmeans = kmeans.labels_

# Add cluster labels to the dataset
df["Cluster"] = y_kmeans

print("\nCustomer Groups:")
print(y_kmeans)

# -----------------------------------
# 5. Count Customers in Each Cluster
# -----------------------------------

print("\nNumber of Customers in Each Group:")

cluster_counts = df["Cluster"].value_counts().sort_index()

print(cluster_counts)

# -----------------------------------
# 6. Display Customer Group Profiles
# -----------------------------------

print("\nCustomer Group Profiles:")

cluster_profiles = df.groupby("Cluster")[
    ["Annual Income (k$)", "Spending Score (1-100)"]
].mean().round(2)

print(cluster_profiles)

# -----------------------------------
# 7. Visualize Customer Segmentation
# -----------------------------------

plt.figure(figsize=(8, 5))

plt.scatter(
    X["Annual Income (k$)"],
    X["Spending Score (1-100)"],
    c=y_kmeans,
    cmap="rainbow",
    s=50
)

# Display cluster centers
plt.scatter(
    kmeans.cluster_centers_[:, 0],
    kmeans.cluster_centers_[:, 1],
    color="black",
    marker="X",
    s=200,
    label="Cluster Centers"
)

plt.xlabel("Annual Income (k$)")
plt.ylabel("Spending Score (1-100)")
plt.title("Customer Segmentation using K-Means")
plt.legend()

plt.show()

# -----------------------------------
# 8. Save Results
# -----------------------------------

df.to_csv("Customer_Segmentation_Results.csv", index=False)

print("\nProject Completed Successfully!")
print("Results saved in Customer_Segmentation_Results.csv")
