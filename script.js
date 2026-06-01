document.addEventListener('DOMContentLoaded', () => {
    fetchMetrics();
    // Refresh data every 30 seconds
    setInterval(fetchMetrics, 30000);
});

async function fetchMetrics() {
    try {
        // Append timestamp to prevent caching
        const response = await fetch(`metrics.json?t=${new Date().getTime()}`);
        if (!response.ok) throw new Error('Network response was not ok');
        
        const data = await response.json();
        
        // Update price
        document.getElementById('latest-price').textContent = `$${data.latest_price}`;
        
        // Update returns
        const retEl = document.getElementById('returns');
        retEl.textContent = `${data.returns}%`;
        retEl.className = 'metric-value ' + (data.returns >= 0 ? 'positive' : 'negative');
        
        // Update volatility
        document.getElementById('volatility').textContent = data.volatility.toFixed(3);
        
        // Update momentum
        const momEl = document.getElementById('momentum');
        momEl.textContent = data.momentum;
        momEl.className = 'metric-value ' + (data.momentum >= 0 ? 'positive' : 'negative');
        
        // Reload image to bypass cache
        const img = document.getElementById('plot-img');
        img.src = `cloud.png?t=${new Date().getTime()}`;
        
    } catch (error) {
        console.error('Error fetching metrics:', error);
    }
}
