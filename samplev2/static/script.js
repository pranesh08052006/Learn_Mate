// Add any custom JavaScript functionality here
document.addEventListener('DOMContentLoaded', function() {
    // Fade out alerts after 5 seconds
    setTimeout(function() {
        let alerts = document.querySelectorAll('.alert');
        alerts.forEach(function(alert) {
            alert.style.transition = 'opacity 0.5s';
            alert.style.opacity = '0';
            setTimeout(function() {
                alert.remove();
            }, 500);
        });
    }, 5000);
});

function showDeleteConfirmation(semester, filename) {
    const modal = new bootstrap.Modal(document.getElementById('deleteConfirmationModal'));
    const form = document.getElementById('deleteForm');
    
    // Update form action
    form.action = `/delete/${encodeURIComponent(semester)}/${encodeURIComponent(filename)}`;
    
    modal.show();
}