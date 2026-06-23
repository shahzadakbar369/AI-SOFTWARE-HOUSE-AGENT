import { useState } from "react";
import CostCard from "./CostCard";
import CodeViewer from "./CodeViewer";
import "./ResultTabs.css";

const TABS = [
  { id: "ba", label: "Business" },
  { id: "arch", label: "Architecture" },
  { id: "plan", label: "Plan" },
  { id: "cost", label: "Cost" },
  { id: "code", label: "Code" },
];

export default function ResultTabs({ data }) {
  const [tab, setTab] = useState("ba");
  const ba = data.business_analysis || {};
  const arch = data.software_architecture || {};
  const plan = data.project_plan || {};

  return (
    <div className="tabs-wrapper">
      <div className="tab-bar">
        {TABS.map((t) => (
          <button
            key={t.id}
            className={`tab-btn ${tab === t.id ? "active" : ""}`}
            onClick={() => setTab(t.id)}
          >
            {t.label}
          </button>
        ))}
      </div>

      <div className="tab-content">
        {tab === "ba" && (
          <div className="section">
            <div className="section-header">
              <h2>{ba.project_name}</h2>
              <p>{ba.project_summary}</p>
              <span className="tag">Target: {ba.target_users}</span>
            </div>
            <div className="two-col">
              <div className="card">
                <h3 className="card-title">Functional Requirements</h3>
                <ul className="item-list">
                  {(ba.functional_requirements || []).map((r, i) => (
                    <li key={i}>{r}</li>
                  ))}
                </ul>
              </div>
              <div className="card">
                <h3 className="card-title">Key Features</h3>
                <ul className="item-list">
                  {(ba.features || []).map((f, i) => (
                    <li key={i}>{f}</li>
                  ))}
                </ul>
              </div>
            </div>
            <div className="card">
              <h3 className="card-title">Non-Functional Requirements</h3>
              <div className="tag-row">
                {(ba.non_functional_requirements || []).map((r, i) => (
                  <span key={i} className="tag">{r}</span>
                ))}
              </div>
            </div>
          </div>
        )}

        {tab === "arch" && (
          <div className="section">
            <div className="section-header">
              <h2>System Architecture</h2>
              <p>{arch.system_overview}</p>
              <span className="tag">{arch.architecture_style}</span>
            </div>
            <div className="card">
              <h3 className="card-title">Tech Stack</h3>
              <div className="stack-grid">
                {Object.entries(arch.tech_stack || {}).map(([k, v]) => (
                  <div key={k} className="stack-item">
                    <span className="stack-label">{k}</span>
                    <span className="stack-value">{v}</span>
                  </div>
                ))}
              </div>
            </div>
            <div className="two-col">
              <div className="card">
                <h3 className="card-title">Database Collections</h3>
                {(arch.database_design || []).map((db, i) => (
                  <div key={i} className="db-item">
                    <span className="db-name">{db.name}</span>
                    <span className="db-fields">{(db.fields || []).join(", ")}</span>
                  </div>
                ))}
              </div>
              <div className="card">
                <h3 className="card-title">API Endpoints</h3>
                {(arch.api_design || []).map((ep, i) => (
                  <div key={i} className="endpoint">
                    <span className={`method method-${ep.method?.toLowerCase()}`}>{ep.method}</span>
                    <span className="endpoint-path">{ep.path}</span>
                  </div>
                ))}
              </div>
            </div>
          </div>
        )}

        {tab === "plan" && (
          <div className="section">
            <div className="section-header">
              <h2>Project Plan</h2>
              <span className="tag">Duration: {plan.estimated_duration}</span>
            </div>
            <div className="card">
              <h3 className="card-title">Phases</h3>
              <div className="phases">
                {(plan.phases || []).map((p, i) => (
                  <div key={i} className="phase">
                    <span className="phase-num">{String(i + 1).padStart(2, "0")}</span>
                    <div>
                      <div className="phase-name">{p.name}</div>
                      <div className="phase-dur">{p.duration}</div>
                    </div>
                  </div>
                ))}
              </div>
            </div>
            <div className="two-col">
              <div className="card">
                <h3 className="card-title">Milestones</h3>
                <ul className="item-list">
                  {(plan.milestones || []).map((m, i) => (
                    <li key={i}>{m}</li>
                  ))}
                </ul>
              </div>
              <div className="card">
                <h3 className="card-title">Team Roles</h3>
                <div className="tag-row">
                  {(plan.team_roles || []).map((r, i) => (
                    <span key={i} className="tag">{r}</span>
                  ))}
                </div>
              </div>
            </div>
          </div>
        )}

        {tab === "cost" && <CostCard cost={data.cost_estimation} />}
        {tab === "code" && <CodeViewer code={data.generated_code} />}
      </div>
    </div>
  );
}