import React, { useState } from "react";
import axios from "axios";

function App() {
  const [date, setDate] = useState("");
  const [month, setMonth] = useState("");
  const [year, setYear] = useState("");
  const [data, setData] = useState([]);

  const fetchByDate = async () => {
    const res = await axios.get(`http://127.0.0.1:8000/weather/date/${date}`);
    setData(res.data);
  };

  const fetchByMonth = async () => {
    const res = await axios.get(`http://127.0.0.1:8000/weather/month/${month}`);
    setData(res.data);
  };

  const fetchStats = async () => {
    const res = await axios.get(`http://127.0.0.1:8000/weather/stats/${year}`);
    setData(res.data);
  };

  return (
    <div style={{ padding: "20px" }}>
      <h1>Delhi Weather Dashboard</h1>

      <div>
        <h3>Search by Date</h3>
        <input type="date" onChange={(e) => setDate(e.target.value)} />
        <button onClick={fetchByDate}>Fetch</button>
      </div>

      <div>
        <h3>Search by Month</h3>
        <input type="number" onChange={(e) => setMonth(e.target.value)} />
        <button onClick={fetchByMonth}>Fetch</button>
      </div>

      <div>
        <h3>Monthly Stats by Year</h3>
        <input type="number" onChange={(e) => setYear(e.target.value)} />
        <button onClick={fetchStats}>Fetch</button>
      </div>

      <pre>{JSON.stringify(data, null, 2)}</pre>
    </div>
  );
}

export default App;