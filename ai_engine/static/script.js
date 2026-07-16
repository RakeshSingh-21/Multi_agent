async function sendMessage() {

    const input = document.getElementById("message");
    const msg = input.value.trim();

    if (!msg) return;
    addMessage("User", msg); 

    input.value = "";

    const res = await fetch("/ask", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({message: msg})
    });

    const data = await res.json();
    console.log("API", data);


    // Text Response
    if (data.action === "text") {
        addMessage("AI", data.response);
    } 

    //Chart Response
    else if (data.action == "chart") {
        addMessage("AI", "📊 Showing chart...")
        renderChart(data.data);
    }
    
}

function addMessage(sender, text) {
    const chat = document.getElementById("chat-box");

    const div = document.createElement("div");
    div.className = "msg";

    div.innerHTML = `<b>${sender}:</b> ${text}`;

    chat.appendChild(div);
    chat.scrollTop = chat.scrollHeight;
}


// Dynamic Chart Render 
// let currentChart = null;
// let currentChartData = null;  // store last data

// function renderChart(chartData) {
//      const chat = document.getElementById("chat-box");

//     // Create container
//     const wrapper = document.createElement("div");
//     wrapper.className = "chart-container";
//     wrapper.style.margin = "10px 0";

//     // Create canvas
//     const canvas = document.createElement("canvas");
//     wrapper.appendChild(canvas);

//     chat.appendChild(wrapper);

//     const ctx = canvas.getContext("2d");

//     new Chart(ctx, {
//         type: chartData.type || "line",
//         data: {
//             labels: chartData.labels,
//             datasets: [{
//                 label: "Response Tokens",
//                 data: chartData.values,
//                 borderWidth: 2,
//                 tension: 0.3
//             }]
//         },
//         options: {
//             responsive: true,
//             plugins: {
//                 legend: {
//                     display: true
//                 }
//             },
//             scales: {
//                 y: {
//                     beginAtZero: true
//                 }
//             }
//         }
//     });

//     chat.scrollTop = chat.scrollHeight;

// }

let currentChart = null;
let currentChartData = null;  // store last data

function renderChart(data) {
    const ctx = document.getElementById("chartCanvas").getContext("2d");

    // store data globally
    currentChartData = data;

    if (currentChart) {
        currentChart.destroy();
    }

    currentChart = new Chart(ctx, {
        type: data.chart_type,
        data: {
            labels: data.labels,
            datasets: [{
                label: data.title,
                data: data.values
            }]
        }
    });
}

function changeChartType(type) {

    if (!currentChartData) return;

    const ctx = document.getElementById("chartCanvas").getContext("2d");

    if (currentChart) {
        currentChart.destroy();
    }

    currentChart = new Chart(ctx, {
        type: type,   // 🔥 switch here
        data: {
            labels: currentChartData.labels,
            datasets: [{
                label: currentChartData.title,
                data: currentChartData.values
            }]
        }
    });
}


