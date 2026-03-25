// Minimal React App entry component with a request button and timing display.
import React from "react";
import axios from "axios";

const API_BASE = process.env.REACT_APP_API_BASE || "/api";

export default function App() {
  const [status, setStatus] = React.useState("unknown");
  const [lastTime, setLastTime] = React.useState(null);
  const [loading, setLoading] = React.useState(false);

  React.useEffect(() => {
    axios
      .get(`${API_BASE}/health`)
      .then((r) => setStatus(r.data.status))
      .catch(() => setStatus("error"));
  }, []);

  async function sendRequest() {
    setLoading(true);
    setLastTime(null);
    try {
      const payload = { name: "demo", description: "created from UI" };
      const r = await axios.post(`${API_BASE}/items`, payload);
      // backend exposes processing time in header `X-Process-Time`
      const header = r.headers["x-process-time"] || null;
      setLastTime(header);
    } catch (err) {
      setLastTime("error");
    } finally {
      setLoading(false);
    }
  }

  return (
    <div style={{ padding: 20 }}>
      <h1>FastReact Frontend</h1>
      <p>Backend status: {status}</p>
      <div style={{ marginTop: 12 }}>
        <button onClick={sendRequest} disabled={loading}>
          {loading ? "Sending..." : "Send request"}
        </button>
      </div>
      <div style={{ marginTop: 12 }}>
        <strong>Last request time:</strong> {lastTime ?? "—"}
      </div>
    </div>
  );
}
