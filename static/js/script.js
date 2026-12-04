
const cpuHistory = [];
const timeLabels = [];
let activityChart = null;

function formatUptime(seconds) {
    const days = Math.floor(seconds / 86400);
    const hours = Math.floor((seconds % 86400) / 3600);
    const minutes = Math.floor((seconds % 3600) / 60);

    return `${days}d ${hours}h ${minutes}m`;
}

function updateDashboard(data) {
    document.getElementById("cpu-usage").textContent =
        `${data.cpu}%`;

    document.getElementById("memory-usage").textContent =
        `${data.memory}%`;

    document.getElementById("disk-usage").textContent =
        `${data.disk}%`;

    document.getElementById("system-uptime").textContent =
        formatUptime(data.uptime);

    document.getElementById("service-status").textContent =
        "Monitoring active";

    document.getElementById("last-updated").textContent =
        `Last updated: ${new Date().toLocaleTimeString()}`;

    cpuHistory.push(data.cpu);
    timeLabels.push(new Date().toLocaleTimeString());

    if (cpuHistory.length > 10) {
        cpuHistory.shift();
        timeLabels.shift();
    }

    if (activityChart) {
        activityChart.data.labels = timeLabels;
        activityChart.data.datasets[0].data = cpuHistory;
        activityChart.update();
    }
}

function createChart() {
    const canvas = document.getElementById("threatChart");

    if (!canvas || typeof Chart === "undefined") {
        return;
    }

    activityChart = new Chart(canvas, {
        type: "line",
        data: {
            labels: timeLabels,
            datasets: [{
                label: "CPU Usage (%)",
                data: cpuHistory,
                borderColor: "#38bdf8",
                backgroundColor: "rgba(56, 189, 248, 0.12)",
                fill: true,
                tension: 0.4
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            scales: {
                y: {
                    beginAtZero: true,
                    max: 100
                }
            }
        }
    });
}

async function fetchMetrics() {
    try {
        const response = await fetch("/api/stats");

        if (!response.ok) {
            throw new Error("Unable to fetch system metrics");
        }

        const data = await response.json();
        updateDashboard(data);

    } catch (error) {
        document.getElementById("service-status").textContent =
            "Monitoring unavailable";

        console.error("Dashboard error:", error);
    }
}

document.addEventListener("DOMContentLoaded", () => {
    createChart();
    fetchMetrics();
    setInterval(fetchMetrics, 10000);
});
