import { useEffect, useState } from "react";

const API = "http://127.0.0.1:8000";

export default function App() {
  const [tasks, setTasks] = useState([]);
  const [title, setTitle] = useState("");
  const [loading, setLoading] = useState(false);
  const [err, setErr] = useState("");

  const loadTasks = async () => {
    setLoading(true);
    setErr("");
    try {
      const res = await fetch(`${API}/tasks`);
      if (!res.ok) throw new Error("HTTP " + res.status);
      setTasks(await res.json());
    } catch (e) {
      setErr(String(e));
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadTasks();
  }, []);

  const addTask = async () => {
    const t = title.trim();
    if (!t) return;
    setErr("");
    try {
      const res = await fetch(`${API}/tasks`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ title: t }),
      });
      if (!res.ok) throw new Error("HTTP " + res.status);
      setTitle("");
      await loadTasks();
    } catch (e) {
      setErr(String(e));
    }
  };

  const toggleDone = async (task) => {
    setErr("");
    try {
      const res = await fetch(`${API}/tasks/${task.id}`, {
        method: "PUT",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ done: !task.done }),
      });
      if (!res.ok) throw new Error("HTTP " + res.status);
      await loadTasks();
    } catch (e) {
      setErr(String(e));
    }
  };

  const removeTask = async (id) => {
    setErr("");
    try {
      const res = await fetch(`${API}/tasks/${id}`, { method: "DELETE" });
      if (!res.ok) throw new Error("HTTP " + res.status);
      await loadTasks();
    } catch (e) {
      setErr(String(e));
    }
  };

  return (
    <div style={{ padding: 24, maxWidth: 640 }}>
      <h1>Task CRUD (Memory)</h1>

      <div style={{ marginBottom: 16 }}>
        <input
          value={title}
          onChange={(e) => setTitle(e.target.value)}
          placeholder="new task"
        />
        <button onClick={addTask} style={{ marginLeft: 8 }}>
          Add
        </button>
      </div>

      {loading && <p>Loading...</p>}
      {err && <p style={{ color: "red" }}>{err}</p>}

      <ul>
        {tasks.map((t) => (
          <li key={t.id} style={{ marginBottom: 8 }}>
            <span style={{ textDecoration: t.done ? "line-through" : "none" }}>
              #{t.id} {t.title}
            </span>
            <button onClick={() => toggleDone(t)} style={{ marginLeft: 8 }}>
              {t.done ? "Undo" : "Done"}
            </button>
            <button onClick={() => removeTask(t.id)} style={{ marginLeft: 8 }}>
              Delete
            </button>
          </li>
        ))}
      </ul>
    </div>
  );
}
