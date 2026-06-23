import { useState } from "react";
import "./InputBox.css";

export default function InputBox({ onGenerate, loading }) {
  const [idea, setIdea] = useState("");

  const handleKey = (e) => {
    if (e.key === "Enter" && (e.metaKey || e.ctrlKey)) onGenerate(idea);
  };

  return (
    <div className="input-wrapper">
      <textarea
        className="idea-input"
        rows={3}
        placeholder="e.g. Build a ride-hailing app like Uber..."
        value={idea}
        onChange={(e) => setIdea(e.target.value)}
        onKeyDown={handleKey}
        disabled={loading}
      />
      <div className="input-footer">
        <span className="input-hint">Ctrl+Enter to generate</span>
        <button
          className="generate-btn"
          onClick={() => onGenerate(idea)}
          disabled={loading || !idea.trim()}
        >
          {loading ? "Generating…" : "Generate Project"}
        </button>
      </div>
    </div>
  );
}