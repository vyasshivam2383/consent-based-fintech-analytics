/**
 * Main Application JavaScript
 * Handles API communication and common functionality
 */

// Configuration
const API_BASE_URL = localStorage.getItem('API_URL') || 'http://localhost:8000/api';

/**
 * Format number as currency (INR)
 */
function formatCurrency(value) {
    return new Intl.NumberFormat('en-IN', {
        style: 'currency',
        currency: 'INR',
        minimumFractionDigits: 0,
        maximumFractionDigits: 0
    }).format(value);
}

/**
 * Format large numbers with K/M suffix
 */
function formatNumber(num) {
    if (num >= 1000000) return (num / 1000000).toFixed(1) + 'M';
    if (num >= 1000) return (num / 1000).toFixed(1) + 'K';
    return num.toFixed(0);
}

/**
 * Check health status and update indicator
 */
async function checkHealthStatus() {
    try {
        const response = await fetch(`${API_BASE_URL}/health`);
        if (response.ok) {
            const data = await response.json();
            updateStatusIndicator('🟢', 'Connected', '#10b981');
            return true;
        } else {
            updateStatusIndicator('🔴', 'Error', '#ef4444');
            return false;
        }
    } catch (error) {
        console.error('Health check failed:', error);
        updateStatusIndicator('🔴', 'Offline', '#ef4444');
        return false;
    }
}

/**
 * Update status indicator in navbar
 */
function updateStatusIndicator(emoji, status, color) {
    const indicator = document.getElementById('status-indicator');
    if (indicator) {
        indicator.textContent = `${emoji} ${status}`;
        indicator.style.color = color;
    }
}

/**
 * Display error message
 */
function showError(message) {
    const errorDiv = document.getElementById('error-message');
    if (errorDiv) {
        errorDiv.textContent = `⚠️ ${message}`;
        errorDiv.style.display = 'block';
    }
    console.error(message);
}

/**
 * Hide error message
 */
function hideError() {
    const errorDiv = document.getElementById('error-message');
    if (errorDiv) {
        errorDiv.style.display = 'none';
    }
}

/**
 * Fetch transaction analytics data
 */
async function fetchTransactionAnalytics() {
    try {
        hideError();
        const response = await fetch(`${API_BASE_URL}/analytics/transactions`);
        if (!response.ok) throw new Error('Failed to fetch transaction data');
        return await response.json();
    } catch (error) {
        showError(error.message);
        return [];
    }
}

/**
 * Fetch credit risk data
 */
async function fetchCreditRiskData() {
    try {
        hideError();
        const response = await fetch(`${API_BASE_URL}/analytics/credit-risk`);
        if (!response.ok) throw new Error('Failed to fetch credit risk data');
        return await response.json();
    } catch (error) {
        showError(error.message);
        return [];
    }
}

/**
 * Fetch credit risk summary
 */
async function fetchCreditRiskSummary() {
    try {
        const response = await fetch(`${API_BASE_URL}/analytics/credit-risk/summary`);
        if (!response.ok) throw new Error('Failed to fetch credit risk summary');
        return await response.json();
    } catch (error) {
        console.error(error);
        return { low: 0, medium: 0, high: 0, total: 0 };
    }
}

/**
 * Populate transaction table on dashboard
 */
async function populateTransactionTable() {
    const tbody = document.getElementById('transactions-body');
    if (!tbody) return;

    const data = await fetchTransactionAnalytics();
    
    if (data.length === 0) {
        tbody.innerHTML = '<tr><td colspan="5" class="loading">No data available</td></tr>';
        return;
    }

    // Update stats
    updateDashboardStats(data);

    // Populate table
    tbody.innerHTML = data.map(row => `
        <tr>
            <td><strong>${row.user_id}</strong></td>
            <td>${row.full_name || 'N/A'}</td>
            <td>${formatCurrency(row.amount)}</td>
            <td>${row.age || 'N/A'}</td>
            <td>${row.city || 'N/A'}</td>
        </tr>
    `).join('');
}

/**
 * Update dashboard statistics
 */
function updateDashboardStats(data) {
    const totalUsers = data.length;
    const totalAmount = data.reduce((sum, row) => sum + (row.amount || 0), 0);
    const avgAmount = totalUsers > 0 ? totalAmount / totalUsers : 0;

    const usersStat = document.getElementById('stat-users');
    const txnsStat = document.getElementById('stat-transactions');
    const avgStat = document.getElementById('stat-avg');

    if (usersStat) usersStat.textContent = formatNumber(totalUsers);
    if (txnsStat) txnsStat.textContent = formatCurrency(totalAmount);
    if (avgStat) avgStat.textContent = formatCurrency(avgAmount);
}

/**
 * Populate risk table on dashboard page
 */
async function populateRiskTable() {
    const tbody = document.getElementById('risk-body');
    if (!tbody) return;

    const data = await fetchCreditRiskData();
    
    if (data.length === 0) {
        tbody.innerHTML = '<tr><td colspan="6" class="loading">No data available</td></tr>';
        return;
    }

    // Update risk summary
    await updateRiskSummary(data);

    // Populate table
    tbody.innerHTML = data.map(row => {
        const riskClass = row.risk.toLowerCase();
        return `
            <tr>
                <td><strong>${row.user_id}</strong></td>
                <td>${row.full_name || 'N/A'}</td>
                <td>${formatCurrency(row.amount)}</td>
                <td><span class="risk-badge ${riskClass}">${row.risk}</span></td>
                <td>${row.age || 'N/A'}</td>
                <td>${row.city || 'N/A'}</td>
            </tr>
        `;
    }).join('');
}

/**
 * Update risk distribution summary
 */
async function updateRiskSummary(data) {
    const summary = await fetchCreditRiskSummary();

    const lowElem = document.getElementById('risk-low');
    const mediumElem = document.getElementById('risk-medium');
    const highElem = document.getElementById('risk-high');

    if (lowElem) lowElem.textContent = summary.low;
    if (mediumElem) mediumElem.textContent = summary.medium;
    if (highElem) highElem.textContent = summary.high;
}

/**
 * Initialize page on load
 */
document.addEventListener('DOMContentLoaded', async () => {
    // Check health on page load
    await checkHealthStatus();

    // Initialize page content based on current page
    if (document.getElementById('transactions-body')) {
        populateTransactionTable();
    }
    if (document.getElementById('risk-body')) {
        populateRiskTable();
    }

    // Refresh data periodically (every 30 seconds)
    setInterval(checkHealthStatus, 30000);
});
