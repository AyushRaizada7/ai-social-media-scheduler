import React, { useState } from "react";

function App() {
  const [topic, setTopic] = useState("");
  const [response, setResponse] = useState(null);

  const handleSubmit = async () => {
    const res = await fetch("http://127.0.0.1:5000/schedule", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ platform: "Instagram", topic }),
    });
    const data = await res.json();
    setResponse(data);
  };

  return (
    <div className="App">
      <h1>AI Social Media Scheduler</h1>
      <input value={topic} onChange={(e) => setTopic(e.target.value)} placeholder="Enter topic..." />
      <button onClick={handleSubmit}>Generate</button>
      {response && (
        <div>
          <h3>Suggested Caption:</h3>
          <p>{response.suggested_caption}</p>
          <h3>Best Time:</h3>
          <p>{response.best_time}</p>
        </div>
      )}
    </div>
  );
}

export default App;
