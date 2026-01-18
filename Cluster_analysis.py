import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.manifold import TSNE
import numpy as np

def perform_text_clustering(file_path, n_clusters=5):
    """
    Performs clustering on the second column of a CSV containing text data.
    """
    print(f"--- Loading {file_path} ---")
    try:
        # Assuming no header based on the snippet provided (59, /ibc...)
        # If your file actually has a header, change header=None to header=0
        df = pd.read_csv(file_path, header=None)
    except FileNotFoundError:
        print("Error: File not found. Please upload 'proposals-of-archway-latest.csv'")
        return

    # Select the second column (index 1)
    # We convert to string to ensure any numbers/mixed types are treated as text
    text_data = df.iloc[:, 1].astype(str)
    print(f"Data loaded. Found {len(text_data)} rows.")
    print("Sample data:\n", text_data.head())

    # 1. Vectorization (Converting text to numbers)
    # TF-IDF helps weigh unique words higher than common ones
    print("\nVectorizing text data...")
    vectorizer = TfidfVectorizer(stop_words='english')
    X = vectorizer.fit_transform(text_data)

    # 2. Determine Optimal Clusters (Elbow Method)
    print("Calculating Elbow Method to find optimal cluster count...")
    inertia = []
    k_range = range(2, 15)  # Testing 2 to 14 clusters
    
    for k in k_range:
        kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
        kmeans.fit(X)
        inertia.append(kmeans.inertia_)

    # Plot Elbow
    plt.figure(figsize=(10, 4))
    plt.plot(k_range, inertia, marker='o')
    plt.title('Elbow Method (Text Clustering)')
    plt.xlabel('Number of Clusters')
    plt.ylabel('Inertia')
    plt.grid(True)
    plt.show()

    # 3. Perform Clustering
    print(f"\nPerforming K-Means with {n_clusters} clusters...")
    kmeans = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
    clusters = kmeans.fit_predict(X)
    
    # Add cluster labels back to original dataframe
    df['Cluster'] = clusters
    df.rename(columns={1: 'Text_Content'}, inplace=True) # Renaming col 2 for clarity

    # 4. Visualization (PCA)
    # We reduce the high-dimensional text vectors to 2D for plotting
    print("Reducing dimensions for visualization...")
    pca = PCA(n_components=2, random_state=42)
    pca_result = pca.fit_transform(X.toarray())
    
    df['x'] = pca_result[:, 0]
    df['y'] = pca_result[:, 1]

    plt.figure(figsize=(12, 8))
    sns.scatterplot(
        x='x', y='y', hue='Cluster', data=df, 
        palette='viridis', s=100, alpha=0.8
    )
    plt.title('Text Clusters Visualization (PCA)')
    plt.legend(title='Cluster')
    plt.grid(True)
    plt.show()

    # 5. Interpret Clusters
    print("\n--- Cluster Insights ---")
    for i in range(n_clusters):
        print(f"\nCluster {i}:")
        # Show top 3 most common strings in this cluster
        examples = df[df['Cluster'] == i]['Text_Content'].value_counts().head(3)
        for text, count in examples.items():
            print(f"  - {text} (Count: {count})")

    # Save results
    output_file = 'text_clustering_results.csv'
    df.to_csv(output_file, index=False)
    print(f"\nResults saved to {output_file}")

if __name__ == "__main__":
    # Run the analysis on your specific file
    perform_text_clustering(r"C:\Users\hkkim\Downloads\proposals-of-archway-latest.csv", n_clusters=5)