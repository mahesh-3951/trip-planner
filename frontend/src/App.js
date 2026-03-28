import React, { useState } from "react";

function App() {
  const [destination, setDestination] = useState("");
  const [result, setResult] = useState("");

  const handleSubmit = async () => {
    const res = await fetch("https://your-backend-url.onrender.com/plan-trip", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({
        destination,
        days: 3,
        budget: "15000 INR"
      })
    });

    const data = await res.json();
    setResult(data.result);
  };

  return (
    <div style={{ padding: 20 }}>
      <h2>Trip Planner</h2>

      <input
        placeholder="Enter destination"
        value={destination}
        onChange={(e) => setDestination(e.target.value)}
      />

      <button onClick={handleSubmit}>Plan Trip</button>

      <pre>{result}</pre>
    </div>
  );
}

export default App;