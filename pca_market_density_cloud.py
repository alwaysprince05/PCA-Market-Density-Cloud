import json
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.decomposition import PCA
from sklearn.cluster import KMeans

# 1. Load Data (sample: random walk if no file)
def load_data(n=500):
    np.random.seed(42)
    price = 100 + np.cumsum(np.random.randn(n))
    dates = pd.date_range(end=pd.Timestamp.today(), periods=n)
    df = pd.DataFrame({'price': price}, index=dates)
    return df

# 2. Feature Engineering
def add_features(df):
    df['returns'] = df['price'].pct_change()
    df['volatility'] = df['returns'].rolling(20).std()
    df['momentum'] = df['price'].diff(10)
    df = df.dropna()
    return df

# 3. PCA
def run_pca(df):
    features = ['returns', 'volatility', 'momentum']
    X = df[features].values
    pca = PCA(n_components=2)
    pcs = pca.fit_transform(X)
    df['pc1'], df['pc2'] = pcs[:,0], pcs[:,1]
    return df, pca

# 4. Plotting
def plot_cloud(df, pca, highlight_last=30):
    plt.figure(figsize=(10,8))
    # Large, soft, semi-transparent purple blobs
    norm = np.linspace(0.2, 1, len(df))
    plt.scatter(
        df['pc1'], df['pc2'],
        s=220, # large blobs
        c=[(0.5,0.3,0.7,a*0.18+0.05) for a in norm], # soft purple, very transparent
        edgecolors='none',
        alpha=1.0 # alpha handled in color
    )
    # Clean PCA arrows
    # PCA arrows removed as requested
    # Minimal grid, colored axis labels
    plt.xlabel('pc1', fontsize=18, color='#a259e6', fontweight='bold')
    plt.ylabel('pc2', fontsize=18, color='#00c47a', fontweight='bold')
    plt.grid(True, alpha=0.13, linestyle='-', linewidth=1)
    plt.title('PCA Market Density Cloud', fontsize=20, fontweight='bold')
    plt.tight_layout()
    plt.savefig('cloud.png')

def export_metrics(df):
    latest = df.iloc[-1]
    metrics = {
        "latest_price": round(float(latest['price']), 2),
        "volatility": round(float(latest['volatility']), 4),
        "momentum": round(float(latest['momentum']), 2),
        "returns": round(float(latest['returns'] * 100), 2)
    }
    with open('metrics.json', 'w') as f:
        json.dump(metrics, f)

if __name__ == "__main__":
    df = load_data()
    df = add_features(df)
    df, pca = run_pca(df)
    plot_cloud(df, pca)
    export_metrics(df)
