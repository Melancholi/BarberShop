'use strict'
function setup(){

    var deleteButtons = document.querySelectorAll('.delete');
    deleteButtons.forEach(function(link) {
        link.addEventListener('click', function(event) {
            event.preventDefault()
            if (confirm("Are you sure you want to delete this?")) {
                window.location.href = link
            }
        });
    });
}
document.addEventListener('DOMContentLoaded',setup)