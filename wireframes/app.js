/* NovaTel — interactions légères pour les maquettes */
function showToast(message) {
  const toast = document.getElementById('toast');
  if (!toast) return;
  toast.textContent = message;
  toast.classList.add('show');
  clearTimeout(window.__toastTimer);
  window.__toastTimer = setTimeout(() => toast.classList.remove('show'), 2600);
}

document.addEventListener('DOMContentLoaded', () => {
  // Sélection de ligne dans les tableaux
  document.querySelectorAll('table.data tbody tr').forEach((row) => {
    row.addEventListener('click', (event) => {
      if (event.target.tagName === 'INPUT') return;
      const checkbox = row.querySelector('input[type="checkbox"]');
      if (!checkbox) return;
      document.querySelectorAll('table.data tbody tr').forEach((r) => r.classList.remove('selected'));
      row.classList.add('selected');
      checkbox.checked = true;
    });
  });

  // Étoiles CSAT
  document.querySelectorAll('.stars').forEach((stars) => {
    const items = Array.from(stars.children);
    items.forEach((star, index) => {
      star.addEventListener('click', () => {
        items.forEach((s, i) => s.classList.toggle('on', i <= index));
        showToast(`Merci pour votre note : ${index + 1}/5`);
      });
    });
  });

  // Onglets simples
  document.querySelectorAll('[data-tab]').forEach((button) => {
    button.addEventListener('click', () => {
      const group = button.closest('[data-tabs]');
      if (!group) return;
      group.querySelectorAll('[data-tab]').forEach((b) => b.classList.remove('active'));
      button.classList.add('active');
    });
  });
});
