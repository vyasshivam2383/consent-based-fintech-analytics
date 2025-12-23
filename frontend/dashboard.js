/**
 * Dashboard Page Specific JavaScript
 * Handles credit risk dashboard features
 */

/**
 * Draw risk distribution chart (simple canvas-based)
 */
async function drawRiskChart() {
    const canvas = document.getElementById('risk-chart');
    if (!canvas) return;

    try {
        const summary = await fetchCreditRiskSummary();
        const ctx = canvas.getContext('2d');
        
        // Simple bar chart using canvas
        const width = canvas.width = canvas.offsetWidth * 2;
        const height = canvas.height = 300 * 2;
        const padding = 60;
        const barWidth = (width - padding * 2) / 3;
        const scale = (height - padding * 2) / Math.max(summary.low, summary.medium, summary.high, 1);

        ctx.fillStyle = '#f9fafb';
        ctx.fillRect(0, 0, width, height);

        // Draw axes
        ctx.strokeStyle = '#d1d5db';
        ctx.lineWidth = 2;
        ctx.beginPath();
        ctx.moveTo(padding, padding);
        ctx.lineTo(padding, height - padding);
        ctx.lineTo(width - padding, height - padding);
        ctx.stroke();

        // Draw bars
        const bars = [
            { label: 'Low', value: summary.low, color: '#10b981' },
            { label: 'Medium', value: summary.medium, color: '#f59e0b' },
            { label: 'High', value: summary.high, color: '#ef4444' }
        ];

        bars.forEach((bar, index) => {
            const x = padding + index * barWidth + barWidth * 0.1;
            const barHeight = bar.value * scale;
            const y = height - padding - barHeight;

            // Draw bar
            ctx.fillStyle = bar.color;
            ctx.fillRect(x, y, barWidth * 0.8, barHeight);

            // Draw label
            ctx.fillStyle = '#1f2937';
            ctx.font = 'bold 16px sans-serif';
            ctx.textAlign = 'center';
            ctx.fillText(bar.label, x + barWidth * 0.4, height - padding + 35);

            // Draw value
            ctx.fillStyle = '#4b5563';
            ctx.font = 'bold 20px sans-serif';
            ctx.fillText(bar.value.toString(), x + barWidth * 0.4, y - 20);
        });

        // Draw title
        ctx.fillStyle = '#1f2937';
        ctx.font = 'bold 24px sans-serif';
        ctx.textAlign = 'center';
        ctx.fillText('Risk Distribution', width / 2, 35);

    } catch (error) {
        console.error('Error drawing chart:', error);
    }
}

/**
 * Initialize dashboard page
 */
document.addEventListener('DOMContentLoaded', async () => {
    if (document.getElementById('risk-chart')) {
        await drawRiskChart();
        // Redraw chart on window resize
        window.addEventListener('resize', drawRiskChart);
    }
});
