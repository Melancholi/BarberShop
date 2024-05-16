'use strict'
function setup(){

    var deleteButtons = document.querySelectorAll('.delete');
    deleteButtons.forEach(function(link) {
        link.addEventListener('click', function(event) {
            var appointmentId = event.target.id;
            if (confirm("Are you sure you want to delete this appointment?")) {
                window.location.href = "/appointment/" + appointmentId + "/delete";
            }
        });
    });
}
document.addEventListener('DOMContentLoaded',setup)