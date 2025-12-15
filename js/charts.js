import { loadCSV } from "./dataLoader.js";

let charts = [];

function destroyOldCharts() {
  charts.forEach(c => c.destroy());
  charts = [];
}

export async function buildDashboard() {
  destroyOldCharts();

  // Line chart
  const monthly = await loadCSV("./data/monthly_sales.csv");
  charts.push(new Chart(document.getElementById("lineRevenue"), {
    type: "line",
    data: {
      labels: monthly.map(r => r.month),
      datasets: [{
        label: "Monthly Revenue ($)",
        data: monthly.map(r => Number(r.revenue)),
        tension: 0.25
      }]
    }
  }));

  // Pie chart
  const coral = await loadCSV("./data/coral_revenue.csv");
  charts.push(new Chart(document.getElementById("pieCoral"), {
    type: "pie",
    data: {
      labels: coral.map(r => r.coral_type),
      datasets: [{
        label: "Coral Revenue",
        data: coral.map(r => Number(r.revenue))
      }]
    }
  }));

  // Bar chart
  const fish = await loadCSV("./data/fish_sales.csv");
  charts.push(new Chart(document.getElementById("barFish"), {
    type: "bar",
    data: {
      labels: fish.map(r => r.fish_type),
      datasets: [{
        label: "Units Sold",
        data: fish.map(r => Number(r.units_sold))
      }]
    }
  }));

  // Scatter chart
  const sizes = await loadCSV("./data/tank_sizes.csv");
  const sizeNums = sizes.map(r => Number(r.tank_size_gallons));
  charts.push(new Chart(document.getElementById("scatterTanks"), {
    type: "scatter",
    data: {
      datasets: [{
        label: "Customer Tank Sizes (gallons)",
        data: sizeNums.map((val, i) => ({ x: i + 1, y: val }))
      }]
    },
    options: {
      scales: {
        x: { title: { display: true, text: "Customer # (synthetic)" } },
        y: { title: { display: true, text: "Tank Size (gallons)" } }
      }
    }
  }));

  // Radar chart
  const health = await loadCSV("./data/livestock_health.csv");
  charts.push(new Chart(document.getElementById("radarHealth"), {
    type: "radar",
    data: {
      labels: health.map(r => r.category),
      datasets: [{
        label: "Store Health Score (0–100)",
        data: health.map(r => Number(r.score))
      }]
    },
    options: { scales: { r: { suggestedMin: 0, suggestedMax: 100 } } }
  }));
}
