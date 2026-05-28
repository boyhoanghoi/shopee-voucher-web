(function () {
  const toast = document.getElementById('toast');

  function showToast(message) {
    if (!toast) return;
    toast.textContent = message;
    toast.classList.add('show');
    window.clearTimeout(window.__toastTimer);
    window.__toastTimer = window.setTimeout(function () {
      toast.classList.remove('show');
    }, 1700);
  }

  async function copyText(text) {
    if (navigator.clipboard && window.isSecureContext) {
      await navigator.clipboard.writeText(text);
      return;
    }

    const input = document.createElement('textarea');
    input.value = text;
    input.style.position = 'fixed';
    input.style.opacity = '0';
    document.body.appendChild(input);
    input.focus();
    input.select();
    document.execCommand('copy');
    document.body.removeChild(input);
  }

  document.addEventListener('click', function (event) {
    const button = event.target.closest('.copy-btn');
    if (!button) return;

    const text = button.getAttribute('data-copy');
    if (!text) return;

    copyText(text)
      .then(function () {
        showToast('Đã copy link rồi ạ');
      })
      .catch(function () {
        showToast('Chưa copy được, hãy copy thủ công nhé');
      });
  });
})();
