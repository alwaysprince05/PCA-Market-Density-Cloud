# PCA Market Density Cloud

![Dashboard](dashboard.png)

## What is this project about?
This project visualizes financial market data in a 2D latent space using Principal Component Analysis (PCA). It creates a smooth, research-style "cloud" plot where each point represents a time window of market features (returns, volatility, momentum). The visualization helps reveal hidden structure and density in the data, making clusters and patterns more apparent than a simple scatter plot.

- **Feature Engineering**: Features are engineered from price data (returns, rolling volatility, momentum).
- **Dimensionality Reduction**: PCA reduces these features to two principal components (PC1, PC2).
- **Visualization**: The result is plotted as a soft, semi-transparent purple cloud.
- **Web Dashboard**: Includes a modern, glassmorphism-styled web dashboard (`index.html`) to visualize the latest financial metrics alongside the projection plot.

## How to run

1. **Clone the repository** to your local machine:
   ```sh
   git clone https://github.com/princemaurya/pca-market-density-cloud.git
   cd pca-market-density-cloud
   ```

2. **Install dependencies** (Python 3.8+ recommended):
   ```sh
   pip install -r requirements.txt
   ```

3. **Run the analysis script:**
   ```sh
   python pca_market_density_cloud.py
   ```
   *This script generates the `cloud.png` plot and a `metrics.json` file containing the latest market data.*

4. **View the Dashboard:**
   Simply open `index.html` in your favorite web browser to view the interactive dashboard visualizing the PCA cloud and current market metrics.

## Relevant Links
- [Principal component analysis (Wikipedia)](https://en.wikipedia.org/wiki/Principal_component_analysis)
- [Kernel density estimation (Wikipedia)](https://en.wikipedia.org/wiki/Kernel_density_estimation)
- [Volatility (finance) (Wikipedia)](https://en.wikipedia.org/wiki/Volatility_(finance))
- [Momentum (technical analysis) (Wikipedia)](https://en.wikipedia.org/wiki/Momentum_(technical_analysis))

---
**dev/creator:** princemaurya

For questions or contributions, please open an issue or pull request.
