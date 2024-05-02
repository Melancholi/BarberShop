'use strict';
function setup(){
    const services = {
        "basic hair cut":[45,"Clippers,Comb,Razor"],
        "Beard cut":[30,"Clippers,Razor"],
        "Hair and Beard cut":[70,"Clippers,Comb,Razor"],
        "hair coloring":[40,"Hair Dye"]
    }
    const serviceSelect = document.getElementById('service_name');

        // Function to update form fields based on selected service name
        function updateFormFields() {
            const serviceName = serviceSelect.value;
            const [price, materials] = services[serviceName];
            document.getElementById('service_price').value = price;
            document.getElementById('service_materials').value = materials;
            document.getElementById('service_price').innerText =price;
            document.getElementById('service_materials').innerText = materials;
        }

        // Add event listener to the select element
        serviceSelect.addEventListener('change', updateFormFields);
}
document.addEventListener("DOMContentLoaded", setup);