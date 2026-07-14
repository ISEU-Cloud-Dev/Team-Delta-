/**
 * Frontend dinámico de administración de notificaciones.
 * Consume la API REST del backend (FastAPI + APScheduler).
 *
 * Endpoints esperados:
 *   GET    /api/notifications?status=<status>
 *   POST   /api/notifications
 *   GET    /api/notifications/:id
 *   PUT    /api/notifications/:id
 *   DELETE /api/notifications/:id
 */

// Verificar si el usuario ha iniciado sesión al cargar la página
document.addEventListener("DOMContentLoaded", () => {
  const loginForm = document.getElementById("login-form");

  if (loginForm) {
    loginForm.addEventListener("submit", (e) => {
      // 1. Evita que el navegador recargue la página por defecto
      e.preventDefault();

      // 2. (Opcional) Guardar un estado para saber que ya se inició sesión
      localStorage.setItem("isLoggedIn", "true");

      // 3. Redirigir a tu vista principal
      window.location.href = "index.html";
    });
  }
});


const API_BASE_URL = "/api/notifications";

const STATUS_LABELS = {
  pending: "Pendiente",
  executed: "Ejecutada",
  cancelled: "Cancelada",
  error: "Error",
};

// ---------- Referencias al DOM ----------
const tbody = document.getElementById("notifications-tbody");
const emptyState = document.getElementById("empty-state");
const loadingState = document.getElementById("loading-state");
const alertBox = document.getElementById("alert-box");
const filterStatus = document.getElementById("filter-status");

const btnNew = document.getElementById("btn-new");
const btnRefresh = document.getElementById("btn-refresh");

const modalOverlay = document.getElementById("modal-overlay");
const modalTitle = document.getElementById("modal-title");
const notificationForm = document.getElementById("notification-form");
const formError = document.getElementById("form-error");
const btnCloseModal = document.getElementById("btn-close-modal");
const btnCancelForm = document.getElementById("btn-cancel-form");

const confirmOverlay = document.getElementById("confirm-overlay");
const btnCancelDelete = document.getElementById("btn-cancel-delete");
const btnConfirmDelete = document.getElementById("btn-confirm-delete");

let pendingDeleteId = null;

// ---------- Utilidades ----------

function showAlert(message, type = "error") {
  alertBox.textContent = message;
  alertBox.className = `alert alert-${type}`;
  alertBox.classList.remove("hidden");
  window.clearTimeout(showAlert._timeout);
  showAlert._timeout = window.setTimeout(() => {
    alertBox.classList.add("hidden");
  }, 5000);
}

function formatDateForDisplay(isoString) {
  const date = new Date(isoString);
  if (Number.isNaN(date.getTime())) return isoString;
  return date.toLocaleString(undefined, {
    dateStyle: "medium",
    timeStyle: "short",
  });
}

// datetime-local necesita "YYYY-MM-DDTHH:mm" en hora local
function isoToDatetimeLocalValue(isoString) {
  const date = new Date(isoString);
  const offsetMs = date.getTimezoneOffset() * 60000;
  const local = new Date(date.getTime() - offsetMs);
  return local.toISOString().slice(0, 16);
}

function datetimeLocalValueToIso(value) {
  // El input entrega hora local; Date la interpreta como local y toISOString la pasa a UTC
  return new Date(value).toISOString();
}

async function apiRequest(path, options = {}) {
  let response;
  try {
    response = await fetch(path, {
      headers: { "Content-Type": "application/json" },
      ...options,
    });
  } catch (networkError) {
    throw new Error("No se pudo conectar con el servidor. Verifica tu conexión.");
  }

  let body = null;
  const text = await response.text();
  if (text) {
    try {
      body = JSON.parse(text);
    } catch (_) {
      body = null;
    }
  }

  if (!response.ok) {
    const detail = (body && (body.detail || body.message)) || `Error ${response.status}`;
    throw new Error(typeof detail === "string" ? detail : JSON.stringify(detail));
  }

  return body;
}

// ---------- Render ----------

function renderNotifications(notifications) {
  tbody.innerHTML = "";

  if (!notifications || notifications.length === 0) {
    emptyState.classList.remove("hidden");
    return;
  }
  emptyState.classList.add("hidden");

  for (const n of notifications) {
    const tr = document.createElement("tr");

    tr.innerHTML = `
      <td data-label="Título">${escapeHtml(n.title)}</td>
      <td data-label="Mensaje">${escapeHtml(n.message)}</td>
      <td data-label="Programada para">${formatDateForDisplay(n.scheduled_time)}</td>
      <td data-label="Estado">
        <span class="status-badge status-${n.status}">${STATUS_LABELS[n.status] || n.status}</span>
      </td>
      <td data-label="Acciones">
        <div class="row-actions">
          <button class="btn btn-secondary btn-edit" data-id="${n.id}">Editar</button>
          <button class="btn btn-danger btn-delete" data-id="${n.id}">Eliminar</button>
        </div>
      </td>
    `;

    tbody.appendChild(tr);
  }

  tbody.querySelectorAll(".btn-edit").forEach((btn) => {
    btn.addEventListener("click", () => openEditModal(btn.dataset.id));
  });
  tbody.querySelectorAll(".btn-delete").forEach((btn) => {
    btn.addEventListener("click", () => openDeleteConfirm(btn.dataset.id));
  });
}

function escapeHtml(str) {
  const div = document.createElement("div");
  div.textContent = str ?? "";
  return div.innerHTML;
}

// ---------- Carga de datos ----------

async function loadNotifications() {
  loadingState.classList.remove("hidden");
  tbody.innerHTML = "";
  emptyState.classList.add("hidden");

  try {
    const status = filterStatus.value;
    const query = status ? `?status=${encodeURIComponent(status)}` : "";
    const data = await apiRequest(`${API_BASE_URL}${query}`);
    renderNotifications(data);
  } catch (err) {
    showAlert(`No se pudieron cargar las notificaciones: ${err.message}`);
  } finally {
    loadingState.classList.add("hidden");
  }
}

// ---------- Modal crear/editar ----------

function openCreateModal() {
  modalTitle.textContent = "Nueva notificación";
  notificationForm.reset();
  document.getElementById("notification-id").value = "";
  formError.classList.add("hidden");
  modalOverlay.classList.remove("hidden");
}

async function openEditModal(id) {
  formError.classList.add("hidden");
  try {
    const n = await apiRequest(`${API_BASE_URL}/${id}`);
    modalTitle.textContent = "Editar notificación";
    document.getElementById("notification-id").value = n.id;
    document.getElementById("title").value = n.title;
    document.getElementById("message").value = n.message;
    document.getElementById("scheduled_time").value = isoToDatetimeLocalValue(n.scheduled_time);
    modalOverlay.classList.remove("hidden");
  } catch (err) {
    showAlert(`No se pudo cargar la notificación: ${err.message}`);
  }
}

function closeModal() {
  modalOverlay.classList.add("hidden");
}

async function handleFormSubmit(event) {
  event.preventDefault();
  formError.classList.add("hidden");

  const id = document.getElementById("notification-id").value;
  const payload = {
    title: document.getElementById("title").value.trim(),
    message: document.getElementById("message").value.trim(),
    scheduled_time: datetimeLocalValueToIso(document.getElementById("scheduled_time").value),
  };

  try {
    if (id) {
      await apiRequest(`${API_BASE_URL}/${id}`, {
        method: "PUT",
        body: JSON.stringify(payload),
      });
      showAlert("Notificación actualizada correctamente.", "success");
    } else {
      await apiRequest(API_BASE_URL, {
        method: "POST",
        body: JSON.stringify(payload),
      });
      showAlert("Notificación creada correctamente.", "success");
    }
    closeModal();
    await loadNotifications();
  } catch (err) {
    formError.textContent = err.message;
    formError.classList.remove("hidden");
  }
}

// ---------- Confirmación de borrado ----------

function openDeleteConfirm(id) {
  pendingDeleteId = id;
  confirmOverlay.classList.remove("hidden");
}

function closeDeleteConfirm() {
  pendingDeleteId = null;
  confirmOverlay.classList.add("hidden");
}

async function confirmDelete() {
  if (!pendingDeleteId) return;
  try {
    await apiRequest(`${API_BASE_URL}/${pendingDeleteId}`, { method: "DELETE" });
    showAlert("Notificación eliminada correctamente.", "success");
    closeDeleteConfirm();
    await loadNotifications();
  } catch (err) {
    showAlert(`No se pudo eliminar la notificación: ${err.message}`);
    closeDeleteConfirm();
  }
}

// ---------- Eventos ----------

btnNew.addEventListener("click", openCreateModal);
btnRefresh.addEventListener("click", loadNotifications);
filterStatus.addEventListener("change", loadNotifications);

btnCloseModal.addEventListener("click", closeModal);
btnCancelForm.addEventListener("click", closeModal);
modalOverlay.addEventListener("click", (e) => {
  if (e.target === modalOverlay) closeModal();
});

notificationForm.addEventListener("submit", handleFormSubmit);

btnCancelDelete.addEventListener("click", closeDeleteConfirm);
btnConfirmDelete.addEventListener("click", confirmDelete);
confirmOverlay.addEventListener("click", (e) => {
  if (e.target === confirmOverlay) closeDeleteConfirm();
});

// ---------- Inicio ----------
document.addEventListener("DOMContentLoaded", loadNotifications);

