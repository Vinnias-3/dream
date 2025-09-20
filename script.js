async function submitDream() {
  const dream = document.getElementById("dreamInput").value;

  if (!dream.trim()) {
    document.getElementById("result").innerHTML = "⚠️ Please enter your dream first!";
    return;
  }

  try {
    const response = await fetch("http://127.0.0.1:5502/analyze", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ dream: dream })
    });

    const data = await response.json();
    document.getElementById("result").innerHTML = `
      <h3>🚀 Action Plan:</h3>
      <p>${data.plan}</p>
    `;
  } catch (error) {
    document.getElementById("result").innerHTML = "❌ Could not connect to backend.";
  }
}
