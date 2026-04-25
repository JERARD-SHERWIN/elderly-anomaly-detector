let routineChart = null;

// Helper function to get CSRF token from cookies
function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        const cookies = document.cookie.split(';');
        for (let i = 0; i < cookies.length; i++) {
            const cookie = cookies[i].trim();
            if (cookie.substring(0, name.length + 1) === (name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}

document.getElementById('routine-form').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const btn = document.getElementById('analyze-btn');
    btn.textContent = 'Analyzing...';
    btn.disabled = true;

    const data = {
        wakeup: document.getElementById('wakeup').value,
        steps: document.getElementById('steps').value,
        meals: document.getElementById('meals').value,
        sleep: document.getElementById('sleep').value
    };

    try {
        const response = await fetch('/api/predict/', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'X-CSRFToken': getCookie('csrftoken')
            },
            body: JSON.stringify(data)
        });

        const result = await response.json();
        displayResults(result);
    } catch (error) {
        alert("Error connecting to server. Make sure Django is running.");
        console.error(error);
    } finally {
        btn.textContent = 'Analyze Routine Status';
        btn.disabled = false;
    }
});

function displayResults(data) {
    const resultsContainer = document.getElementById('results-container');
    const statusBadge = document.getElementById('status-badge');
    const reasonsList = document.getElementById('reasons-list');
    
    // Show container
    resultsContainer.classList.remove('hidden');
    
    // Clear previous reasons
    reasonsList.innerHTML = '';

    // Set status
    if (data.status === 'Normal') {
        statusBadge.textContent = '✅ Status: Normal Routine';
        statusBadge.className = 'badge normal';
        
        const p = document.createElement('p');
        p.textContent = 'The routine aligns with normal daily patterns. All looks well!';
        p.style.color = "var(--text-muted)";
        reasonsList.appendChild(p);
    } else if (data.status === 'Anomaly detected') {
        statusBadge.textContent = '🚨 Status: Anomaly Detected';
        statusBadge.className = 'badge anomaly';
        
        data.reasons.forEach(reason => {
            const div = document.createElement('div');
            div.className = 'reason-item';
            div.textContent = `⚠️ ${reason}`;
            reasonsList.appendChild(div);
        });
    }

    // Render Chart
    renderChart(data.inputs, data.averages);
}

function renderChart(inputs, averages) {
    const ctx = document.getElementById('routineChart').getContext('2d');
    
    // If the chart exists, destroy it so we can re-draw
    if (routineChart) {
        routineChart.destroy();
    }

    // Since scales are different (steps is ~1000s, meals is ~3, time is ~24) 
    // we use a radar chart to normalize the visual shape
    // But to make it clear, we need to normalize the data to percentages based on the average
    
    // Calculate percentage against average (Avg = 100%)
    const getPercent = (val, avg) => Math.round((val / avg) * 100) || 0;

    const inputData = [
        getPercent(inputs.wakeup, averages.wakeup),
        getPercent(inputs.steps, averages.steps),
        getPercent(inputs.meals, averages.meals),
        getPercent(inputs.sleep, averages.sleep)
    ];

    routineChart = new Chart(ctx, {
        type: 'radar',
        data: {
            labels: [
                `Wake Up (${inputs.wakeup} vs Avg ${averages.wakeup.toFixed(1)})`, 
                `Steps (${inputs.steps} vs Avg ${Math.round(averages.steps)})`, 
                `Meals (${inputs.meals} vs Avg ${Math.round(averages.meals)})`, 
                `Sleep (${inputs.sleep} vs Avg ${averages.sleep.toFixed(1)})`
            ],
            datasets: [
                {
                    label: "Today's Routine (% of Normal)",
                    data: inputData,
                    backgroundColor: 'rgba(79, 70, 229, 0.2)',
                    borderColor: 'rgba(79, 70, 229, 1)',
                    pointBackgroundColor: 'rgba(79, 70, 229, 1)',
                    pointBorderColor: '#fff',
                    pointHoverBackgroundColor: '#fff',
                    pointHoverBorderColor: 'rgba(79, 70, 229, 1)'
                },
                {
                    label: "Normal Average (100%)",
                    data: [100, 100, 100, 100],
                    backgroundColor: 'rgba(107, 114, 128, 0.1)',
                    borderColor: 'rgba(107, 114, 128, 0.5)',
                    borderDash: [5, 5],
                    pointBackgroundColor: 'rgba(107, 114, 128, 1)',
                    pointBorderColor: '#fff',
                    pointHoverBackgroundColor: '#fff',
                    pointHoverBorderColor: 'rgba(107, 114, 128, 1)'
                }
            ]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            scales: {
                r: {
                    angleLines: { color: 'rgba(0, 0, 0, 0.05)' },
                    grid: { color: 'rgba(0, 0, 0, 0.05)' },
                    pointLabels: {
                        font: { size: 13, family: "'Inter', sans-serif" },
                        color: '#4b5563'
                    },
                    ticks: {
                        display: false // Hide the radial numbers for cleaner look
                    }
                }
            },
            plugins: {
                legend: {
                    position: 'bottom',
                    labels: {
                        font: { family: "'Inter', sans-serif" },
                        usePointStyle: true
                    }
                },
                tooltip: {
                    callbacks: {
                        label: function(context) {
                            return `${context.dataset.label}: ${context.raw}%`;
                        }
                    }
                }
            }
        }
    });
}
