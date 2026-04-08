from db import get_conn

def list_tasks():
    with get_conn() as conn:
        rows = conn.execute(
            "SELECT id, title, done FROM tasks ORDER BY id DESC"
        ).fetchall()
    return [{"id": r[0], "title": r[1], "done": bool(r[2])} for r in rows]

def create_task(title: str):
    with get_conn() as conn:
        cur = conn.execute(
            "INSERT INTO tasks (title, done) VALUES (?, 0)",
            (title,),
        )
        task_id = cur.lastrowid
        conn.commit()
    return {"id": task_id, "title": title, "done": False}

def update_task(task_id: int, title=None, done=None):
    updates = []
    values = []

    if title is not None:
        updates.append("title = ?")
        values.append(title)
    if done is not None:
        updates.append("done = ?")
        values.append(1 if done else 0)

    if not updates:
        return None, "NO_FIELDS"

    values.append(task_id)

    with get_conn() as conn:
        cur = conn.execute(
            f"UPDATE tasks SET {', '.join(updates)} WHERE id = ?",
            tuple(values),
        )
        conn.commit()
        if cur.rowcount == 0:
            return None, "NOT_FOUND"

        row = conn.execute(
            "SELECT id, title, done FROM tasks WHERE id = ?",
            (task_id,),
        ).fetchone()

    return {"id": row[0], "title": row[1], "done": bool(row[2])}, None

def delete_task(task_id: int):
    with get_conn() as conn:
        cur = conn.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
        conn.commit()
        return cur.rowcount > 0
