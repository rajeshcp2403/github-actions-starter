const list = document.querySelector("#list");
const form = document.querySelector("#form");
const input = document.querySelector("#title");
const message = document.querySelector("#message");

async function api(url, method = "GET", body) {
  const csrf = document.cookie.match(/csrftoken=([^;]+)/)?.[1] ?? "";
  const response = await fetch(url, {
    method,
    headers: { "Content-Type": "application/json", "X-CSRFToken": csrf },
    body: body && JSON.stringify(body),
  });
  if (!response.ok) throw new Error(`Request failed (${response.status})`);
  return response.status === 204 ? null : response.json();
}

async function run(action) {
  try {
    await action();
    const { tasks } = await api("/api/tasks/");
    list.replaceChildren(...tasks.map(row));
    message.textContent = tasks.length ? "" : "No tasks yet. Add one above.";
  } catch (error) {
    message.textContent = error.message;
  }
}

function row(task) {
  const item = document.createElement("li");
  item.className = task.done ? "done" : "";

  const box = document.createElement("input");
  box.type = "checkbox";
  box.checked = task.done;
  box.onchange = () => run(() => api(`/api/tasks/${task.id}/`, "PATCH"));

  const text = document.createElement("span");
  text.textContent = task.title;

  const remove = document.createElement("button");
  remove.textContent = "Delete";
  remove.onclick = () => run(() => api(`/api/tasks/${task.id}/`, "DELETE"));

  item.append(box, text, remove);
  return item;
}

form.onsubmit = (event) => {
  event.preventDefault();
  run(async () => {
    await api("/api/tasks/", "POST", { title: input.value });
    input.value = "";
  });
};

run(async () => {});
