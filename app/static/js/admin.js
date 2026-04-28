// Admin Dashboard JavaScript

document.addEventListener('DOMContentLoaded', function () {
  // auto-dismiss alerts after 4 secs
  const alerts = document.querySelectorAll('.alert');
  alerts.forEach(function (alert) {
    setTimeout(function () {
      const bsAlert = bootstrap.Alert.getOrCreateInstance(alert);
      if (bsAlert) bsAlert.close();
    }, 4000);
  });

  // show selected filename in file inputs
  const fileInputs = document.querySelectorAll('input[type="file"]');
  fileInputs.forEach(function (input) {
    input.addEventListener('change', function () {
      const label = input.nextElementSibling;
      if (label && label.classList.contains('form-text')) return;
      const text = input.files.length > 0 ? input.files[0].name : 'No file chosen';
      const existing = input.parentNode.querySelector('.selected-file-name');
      if (existing) {
        existing.textContent = text;
      } else {
        const span = document.createElement('div');
        span.className = 'selected-file-name text-muted small mt-1';
        span.textContent = 'Selected: ' + text;
        input.parentNode.insertBefore(span, input.nextSibling);
      }
    });
  });
});
