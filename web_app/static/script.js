// Tab switching functionality
function switchTab(event, tabName) {
    event.preventDefault();
    
    // Hide all tab contents
    const tabContents = document.querySelectorAll('.tab-content');
    tabContents.forEach(tab => tab.classList.remove('active'));
    
    // Remove active class from all nav links
    const navLinks = document.querySelectorAll('.nav-links a');
    navLinks.forEach(link => link.classList.remove('active'));
    
    // Show the selected tab
    document.getElementById(tabName).classList.add('active');
    
    // Add active class to clicked nav link
    event.target.classList.add('active');
    
    // Initialize charts if stats tab
    if (tabName === 'stats') {
        initializeStats();
    }
}

// Prediction Form Handler
document.addEventListener('DOMContentLoaded', function() {
    const predictionForm = document.getElementById('predictionForm');
    
    if (predictionForm) {
        predictionForm.addEventListener('submit', function(e) {
            e.preventDefault();
            submitPrediction();
        });
    }
});

function submitPrediction() {
    const formData = {
        gender: document.getElementById('gender').value,
        race_ethnicity: document.getElementById('race_ethnicity').value,
        parental_level_of_education: document.getElementById('parental_level_of_education').value,
        lunch: document.getElementById('lunch').value,
        test_preparation_course: document.getElementById('test_preparation_course').value
    };

    // Validate form data
    if (!Object.values(formData).every(val => val !== '')) {
        showError('Please fill in all fields');
        return;
    }

    // Send prediction request
    fetch('/predict', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify(formData)
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            displayPredictionResult(data.prediction);
        } else {
            showError(data.error || 'Prediction failed');
        }
    })
    .catch(error => {
        console.error('Error:', error);
        showError('Network error: ' + error.message);
    });
}

function displayPredictionResult(score) {
    const resultDiv = document.getElementById('predictionResult');
    const scoreValue = document.getElementById('scoreValue');
    const scoreBar = document.getElementById('scoreBar');
    const scoreMessage = document.getElementById('scoreMessage');
    const errorDiv = document.getElementById('errorMessage');

    // Hide error message
    errorDiv.classList.add('hidden');

    // Update score display
    scoreValue.textContent = score;
    scoreBar.style.width = score + '%';

    // Determine message and color
    let message = '';
    if (score >= 90) {
        message = '🌟 Excellent! Outstanding performance!';
    } else if (score >= 80) {
        message = '👏 Great! Very good performance!';
    } else if (score >= 70) {
        message = '✅ Good! Solid performance!';
    } else if (score >= 60) {
        message = '📚 Average! Keep working hard!';
    } else if (score >= 50) {
        message = '⚠️ Needs improvement! Focus on studies!';
    } else {
        message = '❌ Poor! Intensive support needed!';
    }

    scoreMessage.textContent = message;

    // Show result
    resultDiv.classList.remove('hidden');

    // Scroll to result
    resultDiv.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
}

function showError(message) {
    const errorDiv = document.getElementById('errorMessage');
    const resultDiv = document.getElementById('predictionResult');

    errorDiv.textContent = '❌ ' + message;
    errorDiv.classList.remove('hidden');
    resultDiv.classList.add('hidden');
}

// Batch Prediction Handler
function processBatch() {
    const jsonInput = document.getElementById('batchJsonInput').value.trim();
    
    if (!jsonInput) {
        showBatchError('Please enter JSON data');
        return;
    }

    try {
        const students = JSON.parse(jsonInput);
        
        if (!Array.isArray(students) || students.length === 0) {
            showBatchError('Please provide a valid JSON array of students');
            return;
        }

        // Send batch prediction request
        fetch('/batch_predict', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ students: students })
        })
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                displayBatchResults(data.predictions);
            } else {
                showBatchError(data.error || 'Batch prediction failed');
            }
        })
        .catch(error => {
            console.error('Error:', error);
            showBatchError('Network error: ' + error.message);
        });
    } catch (error) {
        showBatchError('Invalid JSON format: ' + error.message);
    }
}

function displayBatchResults(predictions) {
    const resultsDiv = document.getElementById('batchResults');
    const resultsBody = document.getElementById('batchResultsBody');
    const errorDiv = document.getElementById('batchError');

    // Clear previous results
    resultsBody.innerHTML = '';
    errorDiv.classList.add('hidden');

    // Populate results
    predictions.forEach(pred => {
        const row = document.createElement('tr');
        let performanceText = '';

        if (pred.success) {
            const score = pred.prediction;
            if (score >= 90) {
                performanceText = '🌟 Excellent';
            } else if (score >= 80) {
                performanceText = '👏 Great';
            } else if (score >= 70) {
                performanceText = '✅ Good';
            } else if (score >= 60) {
                performanceText = '📚 Average';
            } else if (score >= 50) {
                performanceText = '⚠️ Needs Improvement';
            } else {
                performanceText = '❌ Poor';
            }

            row.innerHTML = `
                <td>${pred.name}</td>
                <td><strong>${pred.prediction}</strong></td>
                <td>${performanceText}</td>
            `;
        } else {
            row.innerHTML = `
                <td>${pred.name}</td>
                <td colspan="2" style="color: red;">Error: ${pred.error}</td>
            `;
        }

        resultsBody.appendChild(row);
    });

    resultsDiv.classList.remove('hidden');
}

function showBatchError(message) {
    const errorDiv = document.getElementById('batchError');
    const resultsDiv = document.getElementById('batchResults');

    errorDiv.textContent = '❌ ' + message;
    errorDiv.classList.remove('hidden');
    resultsDiv.classList.add('hidden');
}

// Statistics Visualization
let scoreChart = null;

function initializeStats() {
    // Only initialize if not already done
    if (scoreChart) {
        return;
    }

    const ctx = document.getElementById('scoreDistribution');
    if (!ctx) {
        return;
    }

    scoreChart = new Chart(ctx, {
        type: 'bar',
        data: {
            labels: ['0-10', '11-20', '21-30', '31-40', '41-50', '51-60', '61-70', '71-80', '81-90', '91-100'],
            datasets: [{
                label: 'Score Range Distribution',
                data: [0, 2, 4, 8, 15, 22, 28, 18, 12, 8],
                backgroundColor: 'rgba(52, 152, 219, 0.7)',
                borderColor: 'rgba(52, 152, 219, 1)',
                borderWidth: 1,
                borderRadius: 4
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: true,
            indexAxis: 'x',
            scales: {
                y: {
                    beginAtZero: true,
                    ticks: {
                        stepSize: 5
                    }
                }
            },
            plugins: {
                legend: {
                    display: true,
                    position: 'top'
                }
            }
        }
    });

    // Update performance levels (simulated data)
    document.getElementById('excellent').textContent = '8';
    document.getElementById('good').textContent = '30';
    document.getElementById('average').textContent = '45';
    document.getElementById('poor').textContent = '17';
}

// Health check on page load
document.addEventListener('DOMContentLoaded', function() {
    fetch('/health')
    .then(response => response.json())
    .then(data => {
        if (!data.model_loaded) {
            console.warn('Model not loaded. Please train the model first.');
        }
    })
    .catch(error => {
        console.error('Health check failed:', error);
    });

    // Set active tab on first load
    document.querySelector('.nav-links a').classList.add('active');
});
