// User Dashboard JavaScript

document.addEventListener('DOMContentLoaded', function () {
  // auto-dismiss alerts after 4 secs
  const alerts = document.querySelectorAll('.alert');
  alerts.forEach(function (alert) {
    setTimeout(function () {
      const bsAlert = bootstrap.Alert.getOrCreateInstance(alert);
      if (bsAlert) bsAlert.close();
    }, 4000);
  });
});
