import { useState } from "react";
import InputBox from "../components/InputBox";
import ResultTabs from "../components/ResultTabs";
import Loading from "../components/Loading";
import { api } from "../api/client";
import "./Dashboard.css";

export default function Dashboard({ dark, onToggleTheme }) {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const generateProject = async (idea) => {
    setLoading(true);
    setError(null);
    setData(null);
    try {
      const res = await api.post("/analyze", { idea });
      setData(res.data);
    } catch (err) {
      setError("Generation failed. Is the backend running?");
      console.error(err);
    }
    setLoading(false);
  };

  return (
    <div className="dashboard">
      <header className="dashboard-header">
         <button className="theme-toggle" onClick={onToggleTheme} title="Toggle theme">
           {dark ? "☀ Light" : "☾ Dark"}
          </button>
          <div className="header-badge">AI-Powered</div>
          <h1 className="header-title">Software House Agent</h1>
          <p className="header-sub">
            Describe your idea. Get business analysis, architecture, project plan, cost estimate, and generated code.
          </p>
      </header>

      <main className="dashboard-main">
        <InputBox onGenerate={generateProject} loading={loading} />
        {error && <div className="error-banner">{error}</div>}
        {loading && <Loading />}
        {data && <ResultTabs data={data} />}
      </main>
    </div>
  );
}