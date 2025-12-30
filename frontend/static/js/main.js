// Main JS file
document.addEventListener('DOMContentLoaded', function () {
    console.log('Flavor Fusion Loaded');

    // Auto-dismiss alerts
    setTimeout(function () {
        let alerts = document.querySelectorAll('.alert');
        alerts.forEach(function (alert) {
            let bsAlert = new bootstrap.Alert(alert);
            bsAlert.close();
        });
    }, 5000);
});
