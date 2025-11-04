// Bar + Line Chart
const ctx = document.getElementById("categoryChart").getContext("2d");
new Chart(ctx, {
  type: "bar",
  data: {
    labels: stats.categories,
    datasets: [
      { label: "Applicants", data: stats.counts, backgroundColor: ["#00e676","#2196f3","#ffc107","#f44336"] },
      { label: "Avg Score", data: stats.averages, type: "line", borderColor:"#fff", borderWidth:2, fill:false }
    ]
  }
});

// Risk Gauge
const rtx = document.getElementById("riskMeter").getContext("2d");
new Chart(rtx, {
  type: "doughnut",
  data: { labels: stats.categories, datasets: [{ data: stats.counts, backgroundColor:["#00e676","#2196f3","#ffc107","#f44336"], cutout:"75%" }] },
  options: { rotation:-90, circumference:180 }
});

// Delete Entry
async function deleteApplicant(id) {
  if (!confirm("Delete this applicant?")) return;
  await fetch(`/delete/${id}`, { method:"DELETE" });
  document.getElementById(`row-${id}`).remove();
}
