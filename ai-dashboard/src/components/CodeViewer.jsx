import "./CodeViewer.css";
import { useState } from "react";

export default function CodeViewer({ code }) {
  const [activeFile, setActiveFile] = useState(0);

  if (!code) {
    return (
      <div className="code-empty">
        <div className="code-empty-icon">⚙️</div>
        <p>Code generation is not yet wired up, or it failed silently.</p>
        <p className="code-empty-hint">Check that CodeGeneratorAgent is added to your route and the backend logs for CODEGEN FAILED.</p>
      </div>
    );
  }

  const files = code.files || [];
  const structure = code.project_structure;

  if (files.length === 0) {
    return <div className="code-empty"><p>No files were generated.</p></div>;
  }

  const current = files[activeFile];

  return (
    <div className="code-layout">
      {structure && (
        <div className="code-structure">
          <div className="code-structure-title">Project Root: <code>{structure.root}</code></div>
          <div className="folder-list">
            {(structure.folders || []).map((f, i) => (
              <div key={i} className="folder-item">📁 {f}</div>
            ))}
          </div>
        </div>
      )}

      <div className="code-explorer">
        <div className="file-sidebar">
          <div className="sidebar-title">Files ({files.length})</div>
          {files.map((f, i) => (
            <button
              key={i}
              className={`file-btn ${i === activeFile ? "active" : ""}`}
              onClick={() => setActiveFile(i)}
            >
              <span className="file-type">{f.type}</span>
              <span className="file-path">{f.path?.split("/").pop()}</span>
              <span className="file-dir">{f.path}</span>
            </button>
          ))}
        </div>
        <div className="file-viewer">
          <div className="file-viewer-header">
            <span>{current.path}</span>
            <span className="file-type-badge">{current.type}</span>
          </div>
          <pre className="file-content">{current.content}</pre>
        </div>
      </div>
    </div>
  );
}