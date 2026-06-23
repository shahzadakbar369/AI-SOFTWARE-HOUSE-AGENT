export default function Home({ onStart }) {
  return (
    <div style={{ padding: 40 }}>
      <h1>AI Software House Generator</h1>
      <p>Generate full projects using AI pipeline</p>

      <button onClick={onStart}>
        Start
      </button>
    </div>
  );
}