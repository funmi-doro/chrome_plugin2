const BACKEND = 'http://localhost:8000';

async function getActiveTabUrl() {
  return new Promise((resolve) => {
    try {
      chrome.tabs.query({ active: true, currentWindow: true }, (tabs) => {
        const url = tabs && tabs[0] ? tabs[0].url : '';
        resolve(url || '');
      });
    } catch (e) {
      resolve('');
    }
  });
}

function setSrc(path, url) {
  const frame = document.getElementById('frame');
  const u = new URL(BACKEND + path);
  if (url) u.searchParams.set('url', url);
  frame.src = u.toString();
}

async function init() {
  const url = await getActiveTabUrl();
  const buttons = Array.from(document.querySelectorAll('.tabs button'));
  const status = document.getElementById('status');
  buttons.forEach(btn => {
    btn.addEventListener('click', () => {
      buttons.forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      const path = btn.getAttribute('data-path');
      setSrc(path, url);
    });
  });
  // default
  setSrc('/login', url);
  status.textContent = url ? 'Tab: ' + new URL(url).hostname : 'No tab URL';
}

document.addEventListener('DOMContentLoaded', init);