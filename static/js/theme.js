function applyBlueTheme() {
  document.documentElement.style.setProperty('--primary-color', '#1769aa');
  document.documentElement.style.setProperty('--secondary-color', '#f4c430');
  document.body.style.backgroundImage = 'none';
}

function changeTheme(theme) {
  localStorage.setItem('pos-theme', theme);
  applyBlueTheme();
}

function loadTheme() {
  applyBlueTheme();
}

function loadTheme1() {
  applyBlueTheme();
}

document.addEventListener('DOMContentLoaded', applyBlueTheme);
