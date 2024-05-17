'use strict';

function setup() {
    function validateName() {
        const userName = document.querySelector('#user_name').value.trim();
        const errorDiv = document.getElementById('errorName');

        if (userName === "") {
            errorDiv.textContent = "User Name is invalid!";
            return false;
        } else {
            errorDiv.textContent = "";
            return true;
        }
    }

    function validatePassword() {
        const password = document.querySelector('#password').value.trim();
        const errorDiv = document.getElementById('errorPassword');

        if (password === "") {
            errorDiv.textContent = "Password is invalid!";
            return false;
        } else {
            errorDiv.textContent = "";
            return true;
        }
    }

    function validateAll() {
        const isNameValid = validateName();
        const isPasswordValid = validatePassword();

        const submitButton = document.querySelector('input[type="submit"]');
        submitButton.disabled = !(isNameValid && isPasswordValid );
    }

    // Event listeners for input fields to validate on blur
    document.querySelector('#user_name').addEventListener('blur', validateName);
    document.querySelector('#password').addEventListener('blur', validatePassword);

    document.querySelector('input[type="submit"]').addEventListener('mouseenter',validateAll)
    document.querySelector('input[type="submit"]').disabled== true
}

document.addEventListener('DOMContentLoaded', setup);
