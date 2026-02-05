import { useEffect, useState } from "react";
import "./App.css";

const BACKEND_URL = "http://127.0.0.1:8000";

function App() {
  const [activeTab, setActiveTab] = useState("generate");
  const [url, setUrl] = useState("");
  const [quizData, setQuizData] = useState(null);
  const [history, setHistory] = useState([]);
  const [selectedQuiz, setSelectedQuiz] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  useEffect(() => {
    fetchHistory();
  }, []);

  const fetchHistory = async () => {
    const res = await fetch(`${BACKEND_URL}/history`);
    const data = await res.json();
    setHistory(data);
  };

  const generateQuiz = async () => {
    if (!url.trim()) {
      setError("Please enter a Wikipedia URL");
      return;
    }

    setError("");
    setLoading(true);
    setQuizData(null);

    try {
      const res = await fetch(`${BACKEND_URL}/generate-quiz`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ url }),
      });

      const data = await res.json();
      if (!res.ok) throw new Error(data.detail || "Error");

      setQuizData(data);
      fetchHistory();
    } catch (err) {
      setError("Failed to generate quiz");
    }

    setLoading(false);
  };

  const openDetails = async (id) => {
    const res = await fetch(`${BACKEND_URL}/quiz/${id}`);
    const data = await res.json();
    setSelectedQuiz(data);
  };

  // ✅ Remove duplicate titles (keep latest)
  const uniqueHistory = Array.from(
    new Map(history.map(item => [item.title, item])).values()
  );

  return (
    <div className="container">
      <h2>DeepKlarity – AI Wiki Quiz Generator</h2>

      {/* Tabs */}
      <div className="tabs">
        <button
          className={activeTab === "generate" ? "active" : ""}
          onClick={() => setActiveTab("generate")}
        >
          Generate Quiz
        </button>
        <button
          className={activeTab === "history" ? "active" : ""}
          onClick={() => setActiveTab("history")}
        >
          Past Quizzes
        </button>
      </div>

      {/* ================= TAB 1 ================= */}
      {activeTab === "generate" && (
        <div className="tab-content">
          <input
            type="text"
            placeholder="Enter Wikipedia URL"
            value={url}
            onChange={(e) => setUrl(e.target.value)}
          />

          <button onClick={generateQuiz} disabled={loading}>
            {loading ? "Generating..." : "Generate Quiz"}
          </button>

          {error && <p className="error">{error}</p>}

          {quizData && (
            <>
              <h3>{quizData.title}</h3>
              <p>{quizData.summary}</p>

              {quizData.quiz.map((q, i) => (
                <div className="card" key={i}>
                  <b>Q{i + 1}: {q.question}</b>
                  <ul>
                    {q.options.map((opt, idx) => (
                      <li key={idx}>{opt}</li>
                    ))}
                  </ul>
                  <p><i>Answer: {q.answer}</i></p>
                  <p>Difficulty: {q.difficulty}</p>
                </div>
              ))}
            </>
          )}
        </div>
      )}

      {/* ================= TAB 2 ================= */}
      {activeTab === "history" && (
        <div className="tab-content">
          <table>
            <thead>
              <tr>
                <th>Title</th>
                <th>Action</th>
              </tr>
            </thead>
            <tbody>
              {uniqueHistory.map((h) => (
                <tr key={h.id}>
                  <td>{h.title}</td>
                  <td>
                    <button onClick={() => openDetails(h.id)}>
                      View Details
                    </button>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}

      {/* ================= MODAL ================= */}
      {selectedQuiz && (
        <div className="modal">
          <div className="modal-content">
            <h3>{selectedQuiz.title}</h3>

            {selectedQuiz.quiz.map((q, i) => (
              <div key={i} className="card">
                <b>Q{i + 1}: {q.question}</b>
                <ul>
                  {q.options.map((opt, idx) => (
                    <li key={idx}>{opt}</li>
                  ))}
                </ul>
                <p><i>Answer: {q.answer}</i></p>
              </div>
            ))}

            <button onClick={() => setSelectedQuiz(null)}>Close</button>
          </div>
        </div>
      )}
    </div>
  );
}

export default App;
