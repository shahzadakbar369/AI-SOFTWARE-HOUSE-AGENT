import "./CostCard.css";

export default function CostCard({ cost }) {
  if (!cost) return <div className="empty-state">Cost data unavailable.</div>;

  const maxHours = Math.max(...(cost.team_breakdown || []).map((t) => t.hours));

  return (
    <div className="cost-section">
      <div className="cost-hero">
        <div className="cost-stat">
          <span className="cost-amount">${cost.estimated_cost_usd?.toLocaleString()}</span>
          <span className="cost-label">Estimated Total</span>
        </div>
        <div className="cost-divider" />
        <div className="cost-stat">
          <span className="cost-amount">{cost.estimated_hours?.toLocaleString()}</span>
          <span className="cost-label">Total Hours</span>
        </div>
        <div className="cost-divider" />
        <div className="cost-stat">
          <span className="cost-amount">{cost.project_complexity}</span>
          <span className="cost-label">Complexity</span>
        </div>
      </div>

      <div className="card">
        <h3 className="card-title">Team Breakdown</h3>
        <div className="breakdown-list">
          {(cost.team_breakdown || []).map((t, i) => (
            <div key={i} className="breakdown-row">
              <span className="breakdown-role">{t.role}</span>
              <div className="breakdown-bar-wrap">
                <div
                  className="breakdown-bar"
                  style={{ width: `${(t.hours / maxHours) * 100}%` }}
                />
              </div>
              <span className="breakdown-hrs">{t.hours} hrs</span>
            </div>
          ))}
        </div>
      </div>

      <div className="card">
        <h3 className="card-title">Risk Factors</h3>
        <div className="tag-row">
          {(cost.risk_factors || []).map((r, i) => (
            <span key={i} className="risk-tag">{r}</span>
          ))}
        </div>
      </div>
    </div>
  );
}