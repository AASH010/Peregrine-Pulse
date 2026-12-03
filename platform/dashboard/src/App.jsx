// Dashboard skeleton. Screens are placeholders until their tasks (see PROJECT_PLAN.md, concept C07) are done.
const SCREENS = [
  {
    id: "UIX-01",
    week: "Week 1",
    name: "Incident submission",
    purpose: "A user submits an incident with the structured fields.",
  },
  {
    id: "UIX-02 · UIX-04",
    week: "Week 1",
    name: "Operator dashboard",
    purpose: "List of incidents with their status and basic details.",
  },
  {
    id: "UIX-06 · UIX-07",
    week: "Week 2",
    name: "Incident detail",
    purpose: "Priority, location confidence, ranked eligible responders and the reasons.",
  },
  {
    id: "UIX-10",
    week: "Week 3",
    name: "Dispatch status and timeline",
    purpose: "Dispatch, acknowledgment and accepted/declined state, with timeout and escalation events.",
  },
  {
    id: "UIX-11",
    week: "Week 3",
    name: "Responder view",
    purpose: "A simulated responder acknowledges, then accepts or declines.",
  },
  {
    id: "UIX-12",
    week: "Week 3",
    name: "Timeout, escalation and low-confidence states",
    purpose: "Clear, distinguishable states; uncertainty is never hidden.",
  },
];

export default function App() {
  return (
    <main className="page">
      <header>
        <h1>PeregrinePulse Dashboard</h1>
        <p className="notice" role="note">
          Prototype skeleton. Everything shown in this dashboard is simulated and must not be relied upon in a real
          emergency.
        </p>
      </header>
      <section aria-labelledby="planned">
        <h2 id="planned">Planned screens</h2>
        <ul className="cards">
          {SCREENS.map((screen) => (
            <li key={screen.id} className="card">
              <span className="badge">{screen.id}</span> <span className="badge">{screen.week}</span>
              <h3>{screen.name}</h3>
              <p>{screen.purpose}</p>
              <span className="badge badge-simulated">SIMULATED</span>
            </li>
          ))}
        </ul>
      </section>
    </main>
  );
}
