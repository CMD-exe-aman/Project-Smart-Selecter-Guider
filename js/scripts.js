// ===============================
// Read scores from data-* attributes
// ===============================
const scoresElement = document.getElementById("scores");

if (!scoresElement) {
  console.error("Scores element not found");
  throw new Error("Missing #scores element");
}

// Helper to safely parse integers
const getScore = (attr) =>
  parseInt(scoresElement.getAttribute(attr), 10) || 0;

const agileScore = getScore("data-agile");
const scrumScore = getScore("data-scrum");
const waterfallScore = getScore("data-waterfall");
const xpScore = getScore("data-xp");
const spiralScore = getScore("data-spiral");
const incrementalScore = getScore("data-incremental");

const processModel = scoresElement.getAttribute("data-process-model");

// Debug logs
console.log("Selected Process Model:", processModel);
console.log("Initial Scores:", {
  agileScore,
  scrumScore,
  waterfallScore,
  xpScore,
  spiralScore,
  incrementalScore,
});

// ===============================
// Initialize process model votes
// ===============================
const processModelVotes = {
  Agile: agileScore,
  Scrum: scrumScore,
  Waterfall: waterfallScore,
  XP: xpScore,
  Spiral: spiralScore,
  Incremental: incrementalScore,
};

// ===============================
// Apply recommendation bonus
// ===============================
const RECOMMENDATION_BONUS = 10;

if (processModel && processModelVotes.hasOwnProperty(processModel)) {
  processModelVotes[processModel] += RECOMMENDATION_BONUS;
} else {
  console.warn("Invalid or missing process model:", processModel);
}

console.log("Final Votes:", processModelVotes);

// ===============================
// Render Chart.js bar chart
// ===============================
const canvas = document.getElementById("resultChart");

if (!canvas) {
  console.error("Chart canvas not found");
  throw new Error("Missing #resultChart canvas");
}

const ctx = canvas.getContext("2d");

new Chart(ctx, {
  type: "bar",
  data: {
    labels: Object.keys(processModelVotes),
    datasets: [
      {
        label: "Score",
        data: Object.values(processModelVotes),
        backgroundColor: [
          "rgba(255, 99, 132, 0.2)",   // Agile
          "rgba(54, 162, 235, 0.2)",   // Scrum
          "rgba(255, 206, 86, 0.2)",   // Waterfall
          "rgba(75, 192, 192, 0.2)",   // XP
          "rgba(153, 102, 255, 0.2)",  // Spiral
          "rgba(255, 159, 64, 0.2)",   // Incremental
        ],
        borderColor: [
          "rgba(255, 99, 132, 1)",
          "rgba(54, 162, 235, 1)",
          "rgba(255, 206, 86, 1)",
          "rgba(75, 192, 192, 1)",
          "rgba(153, 102, 255, 1)",
          "rgba(255, 159, 64, 1)",
        ],
        borderWidth: 1,
      },
    ],
  },
  options: {
    responsive: true,
    scales: {
      y: {
        beginAtZero: true,
        ticks: {
          stepSize: 2,
        },
      },
    },
    plugins: {
      legend: {
        display: false,
      },
    },
  },
});
