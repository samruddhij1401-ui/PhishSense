
// ==========================================
// PHISHSENSE - MESSAGE ANALYZER
// ==========================================

// Get HTML elements
const messageInput = document.getElementById("message-input");
const analyzeButton = document.getElementById("analyze-button");
const resultContainer = document.getElementById("analysis-result");


// Display a message
function showMessage(message) {
    if (!resultContainer) return;

    resultContainer.replaceChildren();

    const paragraph = document.createElement("p");
    paragraph.textContent = message;

    resultContainer.appendChild(paragraph);
}


// Analyze button functionality
if (analyzeButton && messageInput && resultContainer) {

    analyzeButton.addEventListener("click", async function () {

        const message = messageInput.value.trim();

        if (!message) {
            showMessage("Please enter a message before analyzing.");
            return;
        }

        analyzeButton.disabled = true;
        analyzeButton.textContent = "Analyzing...";

        showMessage("Please wait. PhishSense is analyzing your message.");

        try {

            const response = await fetch("/api/analyze", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({ message: message })
            });

            const data = await response.json();

            if (!response.ok) {
                throw new Error(
                    data.error?.message || "Unable to analyze the message."
                );
            }

            displayResult(data);

            // Refresh dashboard after saving a new analysis
            await loadProgress();

        } catch (error) {

            showMessage("Error: " + error.message);

        } finally {

            analyzeButton.disabled = false;
            analyzeButton.textContent = "Analyze Message →";

        }

    });

}


// Display analysis result
function displayResult(data) {

    resultContainer.replaceChildren();

    const resultCard = document.createElement("div");
    resultCard.className = "analysis-result-card";

    const heading = document.createElement("h3");
    heading.textContent = "Analysis Result";

    const risk = document.createElement("p");
    risk.textContent = "Risk Level: " + data.risk_level;
    risk.className = "risk-level " + data.risk_level;

    const explanation = document.createElement("p");
    explanation.textContent = data.explanation;

    const indicatorHeading = document.createElement("h4");
    indicatorHeading.textContent = "Warning Signs Found";

    const indicatorList = document.createElement("ul");

    if (Array.isArray(data.indicators) && data.indicators.length > 0) {

        data.indicators.forEach(function (indicator) {

            const listItem = document.createElement("li");
            listItem.textContent = indicator;

            indicatorList.appendChild(listItem);

        });

    } else {

        const listItem = document.createElement("li");
        listItem.textContent = "No common warning signs detected.";

        indicatorList.appendChild(listItem);

    }

    resultCard.appendChild(heading);
    resultCard.appendChild(risk);
    resultCard.appendChild(explanation);
    resultCard.appendChild(indicatorHeading);
    resultCard.appendChild(indicatorList);

    resultContainer.appendChild(resultCard);

}


// ==========================================
// PHISHSENSE - CYBER QUIZ
// ==========================================

const cyberQuiz = document.getElementById("cyber-quiz");
const quizResult = document.getElementById("quiz-result");


if (cyberQuiz && quizResult) {

    const correctAnswers = {
        q1: "a",
        q2: "b",
        q3: "c",
        q4: "b",
        q5: "c"
    };

    const answerExplanations = {
        q1: "Phishing is an online scam used to trick people.",
        q2: "Urgent requests for personal information are suspicious.",
        q3: "Avoid unexpected links and verify the message.",
        q4: "Never share your OTP with anyone.",
        q5: "Use the bank's official contact channels."
    };


    cyberQuiz.addEventListener("submit", async function (event) {

        event.preventDefault();

        let score = 0;
        let unanswered = false;

        quizResult.replaceChildren();

        const feedbackList = document.createElement("ul");


        // Check each answer
        for (const question in correctAnswers) {

            const selectedAnswer = cyberQuiz.querySelector(
                `input[name="${question}"]:checked`
            );

            if (!selectedAnswer) {
                unanswered = true;
                break;
            }

            const feedbackItem = document.createElement("li");

            if (selectedAnswer.value === correctAnswers[question]) {

                score++;

                feedbackItem.textContent =
                    question.toUpperCase() + ": Correct! " +
                    answerExplanations[question];

            } else {

                feedbackItem.textContent =
                    question.toUpperCase() + ": Incorrect. Correct option: " +
                    correctAnswers[question].toUpperCase() + ". " +
                    answerExplanations[question];

            }

            feedbackList.appendChild(feedbackItem);

        }


        if (unanswered) {

            quizResult.textContent =
                "Please answer all five questions before submitting.";

            return;
        }


        // Save quiz result in Flask database
        const submitButton = cyberQuiz.querySelector(
            'button[type="submit"]'
        );

        if (submitButton) {
            submitButton.disabled = true;
        }

        let saveMessage = "";
        let savedSuccessfully = false;

        try {

            const response = await fetch("/api/quiz/submit", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    score: score,
                    total_questions: 5
                })
            });

            const data = await response.json();

            if (!response.ok) {
                throw new Error(
                    data.error?.message || "Unable to save quiz result."
                );
            }

            saveMessage = "Quiz result saved successfully.";
            savedSuccessfully = true;

            console.log("Quiz result saved:", data);

        } catch (error) {

            saveMessage =
                "Your score was calculated, but could not be saved.";

            console.error("Quiz saving error:", error);

        } finally {

            if (submitButton) {
                submitButton.disabled = false;
            }

        }


        // Display score
        const scoreHeading = document.createElement("h3");
        scoreHeading.textContent = "Your Score: " + score + "/5";

        quizResult.appendChild(scoreHeading);
        quizResult.appendChild(feedbackList);

        const statusMessage = document.createElement("p");
        statusMessage.textContent = saveMessage;

        quizResult.appendChild(statusMessage);


        // Create Try Again button
        const retryButton = document.createElement("button");

        retryButton.type = "button";
        retryButton.textContent = "Try Again";

        retryButton.addEventListener("click", function () {

            cyberQuiz.reset();
            quizResult.replaceChildren();

        });

        quizResult.appendChild(retryButton);


        // Refresh progress after successful database save
        if (savedSuccessfully) {
            await loadProgress();
        }

    });

}


// ==========================================
// PHISHSENSE - PROGRESS DASHBOARD
// ==========================================

// Keep chart instances so they can be refreshed
let analysisActivityChart = null;
let riskDistributionChart = null;
let warningSignsChart = null;


// Show an empty-state message inside a chart container
function showChartMessage(canvasId, message) {

    const canvas = document.getElementById(canvasId);

    if (!canvas) return;

    canvas.style.display = "none";

    let messageElement = canvas.parentElement.querySelector(
        ".chart-empty-message"
    );

    if (!messageElement) {
        messageElement = document.createElement("p");
        messageElement.className = "chart-empty-message";
        canvas.parentElement.appendChild(messageElement);
    }

    messageElement.textContent = message;
}


// Remove an empty-state message when chart data becomes available
function clearChartMessage(canvasId) {

    const canvas = document.getElementById(canvasId);

    if (!canvas) return;

    canvas.style.display = "block";

    const messageElement = canvas.parentElement.querySelector(
        ".chart-empty-message"
    );

    if (messageElement) {
        messageElement.remove();
    }
}


// ==========================================
// GRAPH 1 - ANALYSIS ACTIVITY
// ==========================================

function createAnalysisActivityChart(graphData) {

    const canvas = document.getElementById("analysis-activity-chart");

    if (!canvas) return;

    if (!graphData || graphData.length === 0) {

        if (analysisActivityChart) {
            analysisActivityChart.destroy();
            analysisActivityChart = null;
        }

        showChartMessage(
            "analysis-activity-chart",
            "No analysis activity recorded yet."
        );

        return;
    }

    clearChartMessage("analysis-activity-chart");

    if (analysisActivityChart) {
        analysisActivityChart.destroy();
    }

    analysisActivityChart = new Chart(canvas, {

        type: "line",

        data: {
            labels: graphData.map(item => item.date),

            datasets: [{
                label: "Messages Checked",
                data: graphData.map(item => item.count),

                borderColor: "#38bdf8",
                backgroundColor: "rgba(56, 189, 248, 0.15)",

                borderWidth: 3,
                tension: 0.3,
                fill: true,
                pointRadius: 5,
                pointHoverRadius: 7
            }]
        },

        options: {

            responsive: true,
            maintainAspectRatio: false,

            plugins: {
                legend: {
                    display: true,
                    labels: {
                        color: "#ffffff"
                    }
                }
            },

            scales: {

                x: {
                    ticks: {
                        color: "#cbd5e1"
                    },
                    grid: {
                        color: "rgba(255,255,255,0.08)"
                    }
                },

                y: {
                    beginAtZero: true,
                    ticks: {
                        precision: 0,
                        color: "#cbd5e1"
                    },
                    grid: {
                        color: "rgba(255,255,255,0.08)"
                    }
                }

            }

        }

    });

}


// ==========================================
// GRAPH 2 - RISK DISTRIBUTION
// ==========================================

function createRiskDistributionChart(graphData) {

    const canvas = document.getElementById("risk-distribution-chart");

    if (!canvas) return;

    const total = graphData.reduce(
        (sum, item) => sum + item.count,
        0
    );

    if (total === 0) {

        if (riskDistributionChart) {
            riskDistributionChart.destroy();
            riskDistributionChart = null;
        }

        showChartMessage(
            "risk-distribution-chart",
            "Analyze some messages to see their risk distribution."
        );

        return;
    }

    clearChartMessage("risk-distribution-chart");

    if (riskDistributionChart) {
        riskDistributionChart.destroy();
    }

    riskDistributionChart = new Chart(canvas, {

        type: "doughnut",

        data: {

            labels: graphData.map(item => {
                return item.risk_level.charAt(0).toUpperCase() +
                    item.risk_level.slice(1);
            }),

            datasets: [{
                data: graphData.map(item => item.count),

                backgroundColor: [
                    "#22c55e",
                    "#f59e0b",
                    "#ef4444"
                ],

                borderColor: "#111827",
                borderWidth: 3
            }]

        },

        options: {

            responsive: true,
            maintainAspectRatio: false,

            plugins: {

                legend: {
                    position: "bottom",
                    labels: {
                        color: "#ffffff",
                        padding: 18
                    }
                }

            }

        }

    });

}


// ==========================================
// GRAPH 3 - COMMON WARNING SIGNS
// ==========================================

function createWarningSignsChart(graphData) {

    const canvas = document.getElementById("warning-signs-chart");

    if (!canvas) return;

    if (!graphData || graphData.length === 0) {

        if (warningSignsChart) {
            warningSignsChart.destroy();
            warningSignsChart = null;
        }

        showChartMessage(
            "warning-signs-chart",
            "No warning signs have been detected yet."
        );

        return;
    }

    clearChartMessage("warning-signs-chart");

    if (warningSignsChart) {
        warningSignsChart.destroy();
    }

    warningSignsChart = new Chart(canvas, {

        type: "bar",

        data: {

            labels: graphData.map(item => item.indicator),

            datasets: [{
                label: "Times Detected",
                data: graphData.map(item => item.count),

                backgroundColor: "#a78bfa",
                borderRadius: 6
            }]

        },

        options: {

            indexAxis: "y",

            responsive: true,
            maintainAspectRatio: false,

            plugins: {

                legend: {
                    display: false
                }

            },

            scales: {

                x: {
                    beginAtZero: true,
                    ticks: {
                        precision: 0,
                        color: "#cbd5e1"
                    },
                    grid: {
                        color: "rgba(255,255,255,0.08)"
                    }
                },

                y: {
                    ticks: {
                        color: "#cbd5e1"
                    },
                    grid: {
                        display: false
                    }
                }

            }

        }

    });

}


// ==========================================
// LOAD PROGRESS AND GRAPH DATA
// ==========================================

async function loadProgress() {

    const analysisList = document.getElementById("recent-analysis-list");
    const quizList = document.getElementById("recent-quiz-list");

    try {

        // 1. Fetch progress data from Flask
        const response = await fetch("/api/progress");

        if (!response.ok) {
            throw new Error("Unable to load progress data.");
        }

        const data = await response.json();
        const stats = data.statistics;


        // 2. Update overview dashboard cards
        const overviewElements = {

            "total-messages": stats.total_messages,
            "suspicious-messages": stats.suspicious_messages,
            "high-risk-messages": stats.high_risk_messages,
            "learning-progress": stats.average_quiz_score + "%"

        };

        for (const id in overviewElements) {

            const element = document.getElementById(id);

            if (element) {
                element.textContent = overviewElements[id];
            }

        }


        // 3. Update My Progress statistics
        const progressElements = {

            "progress-total-messages": stats.total_messages,
            "progress-suspicious-messages": stats.suspicious_messages,
            "progress-high-risk-messages": stats.high_risk_messages,
            "progress-total-quizzes": stats.total_quizzes,
            "progress-average-score": stats.average_quiz_score + "%"

        };

        for (const id in progressElements) {

            const element = document.getElementById(id);

            if (element) {
                element.textContent = progressElements[id];
            }

        }


        // 4. Create all three charts using real database data
        if (typeof Chart !== "undefined" && data.graph_data) {

            createAnalysisActivityChart(
                data.graph_data.analysis_activity
            );

            createRiskDistributionChart(
                data.graph_data.risk_distribution
            );

            createWarningSignsChart(
                data.graph_data.common_warning_signs
            );

        } else if (typeof Chart === "undefined") {

            console.error(
                "Chart.js was not loaded. Check the script order in index.html."
            );

        }


        // 5. Display recent message analysis
        if (analysisList) {

            analysisList.replaceChildren();

            if (data.recent_analysis.length === 0) {

                analysisList.textContent =
                    "No message analysis records yet.";

            } else {

                data.recent_analysis.forEach(function (item) {

                    const record = document.createElement("div");
                    record.className = "activity-item";

                    const heading = document.createElement("h3");
                    heading.textContent =
                        "Risk Level: " + item.risk_level;

                    const indicators = document.createElement("p");
                    indicators.textContent =
                        "Warning Signs: " +
                        (item.indicators.length > 0
                            ? item.indicators.join(", ")
                            : "None detected");

                    const date = document.createElement("small");
                    date.textContent =
                        new Date(item.created_at).toLocaleString();

                    record.appendChild(heading);
                    record.appendChild(indicators);
                    record.appendChild(date);

                    analysisList.appendChild(record);

                });

            }

        }


        // 6. Display recent quiz activity
        if (quizList) {

            quizList.replaceChildren();

            if (data.recent_quizzes.length === 0) {

                quizList.textContent = "No quiz attempts yet.";

            } else {

                data.recent_quizzes.forEach(function (item) {

                    const record = document.createElement("div");
                    record.className = "activity-item";

                    const heading = document.createElement("h3");
                    heading.textContent =
                        "Quiz Score: " +
                        item.score + "/" + item.total_questions;

                    const date = document.createElement("small");
                    date.textContent =
                        new Date(item.created_at).toLocaleString();

                    record.appendChild(heading);
                    record.appendChild(date);

                    quizList.appendChild(record);

                });

            }

        }

    } catch (error) {

        console.error("Progress loading error:", error);

        if (analysisList) {
            analysisList.textContent =
                "Unable to load analysis history.";
        }

        if (quizList) {
            quizList.textContent =
                "Unable to load quiz history.";
        }

    }

}


// Load progress when the page opens
loadProgress();

// ==========================================
// PHISHSENSE - LEARNING CENTRE NAVIGATION
// ==========================================

function openLearningTopic(topicId) {

    document.getElementById("learning-home").hidden = true;

    document.querySelectorAll(".learning-topic").forEach(topic => {
        topic.hidden = true;
    });

    document.getElementById(topicId).hidden = false;
}


function backToLearningHome() {

    document.querySelectorAll(".learning-topic").forEach(topic => {
        topic.hidden = true;
    });

    document.getElementById("learning-home").hidden = false;
}
