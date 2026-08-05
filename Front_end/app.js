const API_BASE_URL = window.location.origin;

let currentBoard = null;
let columns = [];
let allTasks = [];

const boardColumns = document.getElementById("board-columns");
const taskForm = document.getElementById("task-form");
const statusMessage = document.getElementById("status-message");
const taskColumnSelect = document.getElementById("task-column");
const tabLogin = document.getElementById("tab-login");   
const notificationsList = document.getElementById("notifications-list");

function getAuthHeaders() {
  const token = localStorage.getItem("access_token");
  return {
    "Content-Type": "application/json",
    ...(token ? { Authorization: `Bearer ${token}` } : {}),
  };
}

async function request(path, options = {}) {
  const response = await fetch(`${API_BASE_URL}${path}`, {
    ...options,
    headers: {
      ...getAuthHeaders(),
      ...(options.headers || {}),
    },
  });

  const text = await response.text();
  let body = null;
  if (text) {
    try {
      body = JSON.parse(text);
    } catch {
      body = null;
    }
  }

  if (!response.ok) {
    throw new Error(body?.detail || body?.message || `Error ${response.status}`);
  }

  return body;
}

async function ensureSession() {
  const token = localStorage.getItem("access_token");
  if (!token) {
    window.location.replace("login.html");
    return false;
  }

  try {
    await request("/auth/me");
    return true;
  } catch (error) {
    localStorage.removeItem("access_token");
    window.location.replace("login.html");
    return false;
  }
}

async function initBoard() {
  const currentUser = await request("/auth/me");
  const boards = await request("/tableros");
  const userBoards = boards.filter((board) => board.usuario_id === currentUser.id);

  if (userBoards.length > 0) {
    currentBoard = userBoards[0];
  } else {
    currentBoard = await request("/tableros", {
      method: "POST",
      body: JSON.stringify({
        nombre: "Tablero principal",
        descripcion: "Tablero gestionado desde el frontend",
        usuario_id: currentUser.id,
      }),
    });
  }

  columns = await request(`/tableros/${currentBoard.id}/columnas`);
  if (!columns.length) {
    const defaults = [
      { nombre: "Por hacer", posicion: 1 },
      { nombre: "En progreso", posicion: 2 },
      { nombre: "Hecho", posicion: 3 },
    ];

    columns = [];
    for (const column of defaults) {
      const created = await request(`/tableros/${currentBoard.id}/columnas`, {
        method: "POST",
        body: JSON.stringify(column),
      });
      columns.push(created);
    }
  }

  populateColumnOptions();
  await loadTasks();
}

async function loadTasks() {
  const taskMap = {};
  for (const column of columns) {
    taskMap[column.id] = await request(`/tareas/columnas/${column.id}`);
  }
  allTasks = Object.values(taskMap).flat();
  renderBoard(taskMap);
}

function populateColumnOptions() {
  taskColumnSelect.innerHTML = "";
  columns.forEach((column) => {
    const option = document.createElement("option");
    option.value = column.id;
    option.textContent = column.nombre;
    taskColumnSelect.appendChild(option);
  });
}

function renderBoard(taskMap) {
  if (!boardColumns) return;

  boardColumns.innerHTML = "";
  columns.forEach((column) => {
    const colCard = document.createElement("section");
    colCard.className = "column-card";

    const tasks = (taskMap[column.id] || []).sort((a, b) => a.id - b.id);
    colCard.innerHTML = `
      <div class="column-header">
        <h3>${column.nombre}</h3>
        <span>${tasks.length}</span>
      </div>
      <div class="task-list"></div>
    `;

    const taskList = colCard.querySelector(".task-list");
    tasks.forEach((task) => {
      const taskCard = document.createElement("article");
      taskCard.className = "task-card";
      taskCard.innerHTML = `
        <div class="task-title-row">
          <strong>${task.titulo}</strong>
          <span class="priority">${task.prioridad || "Media"}</span>
        </div>
        <p>${task.descripcion}</p>
        <div class="task-meta">
          <span>Responsable: ${task.responsable || "Sin asignar"}</span>
          <span>Vence: ${task.fecha_vencimiento ? new Date(task.fecha_vencimiento).toLocaleString() : "Sin fecha"}</span>
        </div>
        <label class="move-label">Mover a
          <select class="task-move" data-id="${task.id}">
            ${columns.map((option) => `<option value="${option.id}" ${option.id === column.id ? "selected" : ""}>${option.nombre}</option>`).join("")}
          </select>
        </label>
      `;

      taskCard.querySelector(".task-move").addEventListener("change", (event) => {
        moveTask(task.id, event.target.value);
      });
      taskList.appendChild(taskCard);
    });

    boardColumns.appendChild(colCard);
  });

  statusMessage.textContent = `Tablero cargado · ${allTasks.length} tareas visibles`;
}

async function createTask(event) {
  event.preventDefault();
  const payload = {
    titulo: document.getElementById("task-title").value.trim(),
    descripcion: document.getElementById("task-description").value.trim(),
    fecha_vencimiento: new Date(document.getElementById("task-due").value).toISOString(),
    responsable: document.getElementById("task-responsible").value.trim(),
    prioridad: document.getElementById("task-priority").value,
    completada: false,
  };

  const columnId = taskColumnSelect.value;
  await request(`/tareas/tableros/${currentBoard.id}/columnas/${columnId}`, {
    method: "POST",
    body: JSON.stringify(payload),
  });

  taskForm.reset();
  await loadTasks();
}

async function moveTask(taskId, targetColumnId) {
  await request(`/tareas/${taskId}`, {
    method: "PUT",
    body: JSON.stringify({ columna_id: Number(targetColumnId) }),
  });
  await loadTasks();
}

async function loadNotifications() {
  if (!notificationsList) return;

  try {
    const notifications = await request("/notificaciones");
    if (!Array.isArray(notifications) || !notifications.length) {
      notificationsList.innerHTML = "<p>No hay notificaciones por ahora.</p>";
      return;
    }

    notificationsList.innerHTML = notifications
      .slice(0, 5)
      .map((item) => `<div class="task-card"><strong>${item.estado || "Pendiente"}</strong><p>${item.mensaje}</p></div>`)
      .join("");
  } catch (error) {
    notificationsList.innerHTML = `<p>No se pudieron cargar las notificaciones.</p>`;
  }
}

async function refreshDashboard() {
  statusMessage.textContent = "Actualizando tablero…";
  await initBoard();
  await loadNotifications();
}

document.addEventListener("DOMContentLoaded", async () => {
  if (!(await ensureSession())) return;

  taskForm.addEventListener("submit", createTask);
  document.getElementById("btn-refresh").addEventListener("click", refreshDashboard);
  document.getElementById("btn-logout").addEventListener("click", () => {
    localStorage.removeItem("access_token");
    window.location.replace("login.html");
  });
  document.getElementById("btn-notifications").addEventListener("click", async () => {
    try {
      await request("/notificaciones/recordatorios", { method: "POST" });
      await loadNotifications();
      statusMessage.textContent = "Recordatorios generados";
    } catch (error) {
      statusMessage.textContent = error.message;
    }
  });

  await initBoard();
  await loadNotifications();
  setInterval(() => {
    refreshDashboard().catch(() => { });
  }, 30000);
});

