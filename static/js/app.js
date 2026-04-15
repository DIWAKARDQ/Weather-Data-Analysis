// Setup Chart Defaults for Dark Theme
Chart.defaults.color = '#94A3B8';
Chart.defaults.borderColor = 'rgba(255,255,255,0.05)';
Chart.defaults.font.family = "'Outfit', sans-serif";

document.addEventListener("DOMContentLoaded", () => {
    fetchData();
});

async function fetchData() {
    try {
        const [statsRes, trendsRes, corrRes, citiesRes] = await Promise.all([
            fetch('/api/stats'),
            fetch('/api/trends'),
            fetch('/api/correlation'),
            fetch('/api/cities')
        ]);
        
        const stats = await statsRes.json();
        const trends = await trendsRes.json();
        const corr = await corrRes.json();
        const cities = await citiesRes.json();
        
        updateKPIs(stats);
        renderStatsTable(stats);
        renderSeasonalChart(trends);
        renderCityChart(cities);
        renderCorrelationHeatmap(corr); // We'll use a bubble chart as a makeshift heatmap in ChartJS
        
    } catch(err) {
        console.error("Error fetching data:", err);
    }
}

function updateKPIs(stats) {
    if (!stats || !stats.Temperature_C) return;
    document.getElementById('kpi-temp').textContent = stats.Temperature_C.Mean + '°C';
    document.getElementById('kpi-humidity').textContent = stats.Humidity_Pct.Mean + '%';
    document.getElementById('kpi-rainfall').textContent = stats.Rainfall_mm.Mean + 'mm';
    document.getElementById('kpi-records').textContent = stats.Total_Records;
}

function renderStatsTable(stats) {
    const tbody = document.querySelector('#stats-table tbody');
    tbody.innerHTML = '';
    
    const variables = ["Temperature_C", "Humidity_Pct", "Rainfall_mm", "Wind_Speed_kmh"];
    const labels = ["Temperature (°C)", "Humidity (%)", "Rainfall (mm)", "Wind Speed (km/h)"];
    
    variables.forEach((v, index) => {
        if(stats[v]) {
            const tr = document.createElement('tr');
            tr.innerHTML = `
                <td><strong>${labels[index]}</strong></td>
                <td>${stats[v].Mean}</td>
                <td>${stats[v].Median}</td>
                <td>${stats[v].Std_Dev}</td>
                <td>${stats[v].Min}</td>
                <td>${stats[v].Max}</td>
            `;
            tbody.appendChild(tr);
        }
    });
}

function renderSeasonalChart(trends) {
    const ctx = document.getElementById('seasonalChart').getContext('2d');
    
    // Gradient definitions
    const gradientTemp = ctx.createLinearGradient(0, 0, 0, 400);
    gradientTemp.addColorStop(0, 'rgba(239, 68, 68, 0.5)'); // Red-ish
    gradientTemp.addColorStop(1, 'rgba(239, 68, 68, 0.0)');
    
    const gradientRain = ctx.createLinearGradient(0, 0, 0, 400);
    gradientRain.addColorStop(0, 'rgba(56, 189, 248, 0.8)'); // Blue 
    gradientRain.addColorStop(1, 'rgba(56, 189, 248, 0.2)');

    new Chart(ctx, {
        type: 'line',
        data: {
            labels: trends.Months,
            datasets: [
                {
                    label: 'Temperature (°C)',
                    data: trends.Temperature_C,
                    borderColor: '#EF4444',
                    backgroundColor: gradientTemp,
                    tension: 0.4,
                    fill: true,
                    yAxisID: 'y'
                },
                {
                    label: 'Humidity (%)',
                    data: trends.Humidity_Pct,
                    borderColor: '#10B981',
                    tension: 0.4,
                    yAxisID: 'y'
                },
                {
                    label: 'Rainfall (mm)',
                    data: trends.Rainfall_mm,
                    type: 'bar',
                    backgroundColor: gradientRain,
                    borderRadius: 4,
                    yAxisID: 'y1'
                }
            ]
        },
        options: {
            responsive: true,
            interaction: { mode: 'index', intersect: false },
            plugins: {
                legend: { position: 'top' }
            },
            scales: {
                y: { type: 'linear', display: true, position: 'left' },
                y1: { type: 'linear', display: true, position: 'right', grid: { drawOnChartArea: false } }
            }
        }
    });
}

function renderCityChart(cities) {
    const ctx = document.getElementById('cityChart').getContext('2d');
    
    new Chart(ctx, {
        type: 'bar',
        data: {
            labels: cities.Cities,
            datasets: [
                {
                    label: 'Temperature (°C)',
                    data: cities.Temperature_C,
                    backgroundColor: '#F59E0B',
                    borderRadius: 4
                },
                {
                    label: 'Rainfall (mm)',
                    data: cities.Rainfall_mm,
                    backgroundColor: '#3B82F6',
                    borderRadius: 4
                }
            ]
        },
        options: { responsive: true }
    });
}

function renderCorrelationHeatmap(corrData) {
    const ctx = document.getElementById('correlationChart').getContext('2d');
    
    const labels = ["Temperature_C", "Humidity_Pct", "Rainfall_mm", "Wind_Speed_kmh"];
    const displayLabels = ["Temp", "Humidity", "Rainfall", "Wind"];
    
    // Create bubble dataset to simulate heatmap
    const dataPoints = [];
    
    for(let i=0; i<labels.length; i++) {
        for(let j=0; j<labels.length; j++) {
            const val = corrData[labels[i]]?.[labels[j]] || 0;
            // Map value (-1 to 1) to color
            const intensity = Math.abs(val);
            const isPos = val >= 0;
            const r = isPos ? 56 : 239; // Blue vs Red
            const g = isPos ? 189 : 68;
            const b = isPos ? 248 : 68;
            
            dataPoints.push({
                x: j,
                y: i,
                r: intensity * 20 + 5, // size based on correlation strength
                v: val,
                bg: `rgba(${r}, ${g}, ${b}, ${0.4 + intensity * 0.6})`
            });
        }
    }

    new Chart(ctx, {
        type: 'bubble',
        data: {
            datasets: [{
                label: 'Correlation',
                data: dataPoints,
                backgroundColor: (ctx) => ctx.raw ? ctx.raw.bg : '#000'
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: { display: false },
                tooltip: {
                    callbacks: {
                        label: function(context) {
                            const v = context.raw.v;
                            const labelX = displayLabels[context.raw.x];
                            const labelY = displayLabels[context.raw.y];
                            return `${labelY} vs ${labelX}: ${v}`;
                        }
                    }
                }
            },
            scales: {
                x: {
                    ticks: { callback: function(val, index) { return displayLabels[index]; } },
                    grid: { display: false }, max: 3.5, min: -0.5
                },
                y: {
                    ticks: { callback: function(val, index) { return displayLabels[index]; } },
                    grid: { display: false }, max: 3.5, min: -0.5
                }
            }
        }
    });
}
