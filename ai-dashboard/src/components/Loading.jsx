import "./Loading.css";

export default function Loading() {
  const steps = [
    "Business Analysis",
    "Software Architecture",
    "Project Plan",
    "Cost Estimation",
    "Code Generation",
  ];

  return (
    <div className="loading-wrapper">
      <div className="loading-spinner" />
      <p className="loading-title">Running AI pipeline…</p>
      <div className="loading-steps">
        {steps.map((s) => (
          <div key={s} className="loading-step">{s}</div>
        ))}
      </div>
    </div>
  );
}