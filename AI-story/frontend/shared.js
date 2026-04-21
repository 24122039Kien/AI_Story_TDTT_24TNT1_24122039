const API_BASE = localStorage.getItem('story_api_base') || 'http://127.0.0.1:8000';

const storage = {
  get selectedWorld() {
    const raw = localStorage.getItem('story_selected_world');
    return raw ? JSON.parse(raw) : null;
  },
  set selectedWorld(value) {
    localStorage.setItem('story_selected_world', JSON.stringify(value));
  },
  get draftCharacter() {
    const raw = localStorage.getItem('story_character_draft');
    return raw ? JSON.parse(raw) : null;
  },
  set draftCharacter(value) {
    localStorage.setItem('story_character_draft', JSON.stringify(value));
  },
  get sessionId() {
    return sessionStorage.getItem('story_session_id') || null;
  },
  set sessionId(value) {
    if (value) sessionStorage.setItem('story_session_id', value);
    else sessionStorage.removeItem('story_session_id');
  },
  get theme() {
    return localStorage.getItem('story_theme') || 'light';
  },
  set theme(value) {
    if (value === 'dark') localStorage.setItem('story_theme', 'dark');
    else localStorage.setItem('story_theme', 'light');
  },
  clearGameSession() {
    sessionStorage.removeItem('story_session_id');
  }
  
};
function applyTheme() {
  document.body.classList.remove('theme-light', 'theme-dark');
  document.body.classList.add(storage.theme === 'dark' ? 'theme-dark' : 'theme-light');
}

function toggleTheme() {
  storage.theme = storage.theme === 'dark' ? 'light' : 'dark';
  applyTheme();
  updateThemeButtons();
}
function updateThemeButtons() {
  qsa('[data-theme-toggle]').forEach(btn => {
    btn.textContent = storage.theme === 'dark' ? '☀ Chế độ sáng' : '🌙 Chế độ tối';
  });
}

function qs(selector, root = document) { return root.querySelector(selector); }
function qsa(selector, root = document) { return [...root.querySelectorAll(selector)]; }
function esc(str) {
  return String(str ?? '')
    .replace(/&/g,'&amp;')
    .replace(/</g,'&lt;')
    .replace(/>/g,'&gt;')
    .replace(/"/g,'&quot;')
    .replace(/'/g,'&#39;');
}
function safeFetch(path, options = {}) {
  return fetch(API_BASE + path, options).then(async res => {
    if (!res.ok) {
      const text = await res.text();
      throw new Error(text || `HTTP ${res.status}`);
    }
    return res.json();
  });
}
function go(url) { window.location.href = url; }
document.addEventListener('DOMContentLoaded', () => {
  applyTheme();
  updateThemeButtons();

  qsa('[data-theme-toggle]').forEach(btn => {
    btn.addEventListener('click', () => {
      toggleTheme();
      updateThemeButtons();
    });
  });
});
function updateThemeButtons() {
  qsa('[data-theme-toggle]').forEach(btn => {
    btn.textContent =
      storage.theme === 'dark'
        ? '☀ Chế độ sáng'
        : '🌙 Chế độ tối';
  });
}