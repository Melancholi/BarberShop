"use strict";
function setup (){
    const type_selector = document.getElementById('user_type');
    // Toggle the inputs initially to disable then
    toggleInput();
    
    function toggleInput (e){
        const user_type = type_selector.value;
        if (user_type == 'professional'){
            document.getElementById('pay_rate').disabled = false;
            document.getElementById('specialty').disabled = false;
        }
        else {
            document.getElementById('pay_rate').disabled = true;
            document.getElementById('specialty').disabled = true;
        }
    }

    // If the user changes the user type select inputs will be disabled
    type_selector.addEventListener('change',toggleInput);
}

document.addEventListener("DOMContentLoaded", setup);

