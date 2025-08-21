// If needed for additional interactivity
document.addEventListener('DOMContentLoaded', function() {
    const sidebar = document.getElementById('sidebar');
    sidebar.addEventListener('mouseenter', function() {
        sidebar.classList.add('expanded');
    });
    sidebar.addEventListener('mouseleave', function() {
        sidebar.classList.remove('expanded');
    });
});