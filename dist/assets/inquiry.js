(() => {
  function mailUrl(subject, name, message) {
    const body = [message.trim(), name.trim() ? `Name: ${name.trim()}` : ''].filter(Boolean).join('\n\n');
    return `mailto:hello@smeerws.at?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;
  }
  if (typeof module !== 'undefined') module.exports = { mailUrl };
  if (typeof document === 'undefined') return;
  const dialog = document.querySelector('#work-inquiry');
  if (!dialog || typeof dialog.showModal !== 'function') return;
  let trigger;
  document.querySelectorAll('.inquiry-link').forEach(link => link.addEventListener('click', event => {
    event.preventDefault();
    trigger = link;
    document.querySelector('#inquiry-heading').textContent = link.dataset.subject;
    dialog.showModal();
  }));
  dialog.addEventListener('close', () => { if (trigger) trigger.focus(); });
  document.querySelector('#inquiry-form').addEventListener('submit', event => {
    event.preventDefault();
    window.location.href = mailUrl(trigger.dataset.subject,
      document.querySelector('#inquiry-name').value, document.querySelector('#inquiry-message').value);
  });
})();
