const BASE = import.meta.env.VITE_API_BASE_URL || "http://localhost:4000";

export async function createSession(displayName) {
  const r = await fetch(`${BASE}/session`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ displayName }),
  });
  return r.json();
}
// TODO (Phase 11): startQuiz, answer, finish, getResults.
