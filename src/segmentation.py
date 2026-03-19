import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

def perform_clustering(rfm, n_clusters=4):
    rfm_log = np.log1p(rfm)

    scaler = StandardScaler()
    scaled = scaler.fit_transform(rfm_log)

    kmeans = KMeans(n_clusters=n_clusters, random_state=42)
    rfm['Cluster'] = kmeans.fit_predict(scaled)

    return rfm, kmeans