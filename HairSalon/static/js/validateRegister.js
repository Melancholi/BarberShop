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

    function validateEmail() {
        const email = document.querySelector('#email').value;
        const errorDiv = document.getElementById('errorEmail');
        //matches for values that have:
        //at least one character not a whitespace or @
        //followed by a @
        //another at least one character
        //a dot
        //another at least one character
        const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

        if (email === "" || !emailRegex.test(email)) {
            errorDiv.textContent = "Email is invalid!";
            return false;
        } else {
            errorDiv.textContent = "";
            return true;
        }
    }

    function validatePassword() {
        const password = document.querySelector('#password').value;
        const errorDiv = document.getElementById('errorPassword');

        if (password === "") {
            errorDiv.textContent = "Password is invalid!";
            return false;
        } else {
            errorDiv.textContent = "";
            return true;
        }
    }

    function validateConfirmPassword() {
        const password = document.querySelector('#password').value;
        const confirmPassword = document.querySelector('#confirm_password').value;
        const errorDiv = document.getElementById('errorConfirm');

        if (confirmPassword === "" || confirmPassword !== password) {
            errorDiv.textContent = "Passwords do not match!";
            return false;
        } else {
            errorDiv.textContent = "";
            return true;
        }
    }

    function validatePhoneNumber() {
        const phoneNumber = document.querySelector('#phone_number').value;
        const errorDiv = document.getElementById('errorPhone');
        const phoneRegex = /^[0-9\-]+$/;

        if (phoneNumber === "" || !phoneRegex.test(phoneNumber)) {
            errorDiv.textContent = "Phone Number is invalid!";
            return false;
        } else {
            errorDiv.textContent = "";
            return true;
        }
    }

    function validateAddress() {
        const address = document.querySelector('#address').value;
        const errorDiv = document.getElementById('errorAddress');

        if (address === "") {
            errorDiv.textContent = "Address is invalid!";
            return false;
        } else {
            errorDiv.textContent = "";
            return true;
        }
    }

    function validateAge() {
        const age = document.querySelector('#age').value;
        const errorDiv = document.getElementById('errorAge');
        const ageNumber = parseInt(age);

        if (age === "" || ageNumber < 0 || isNaN(ageNumber)) {
            errorDiv.textContent = "Age must be a positive number!";
            return false;
        } else {
            errorDiv.textContent = "";
            return true;
        }
    }

    function validateAll() {
        const isNameValid = validateName();
        const isEmailValid = validateEmail();
        const isPasswordValid = validatePassword();
        const isConfirmPasswordValid = validateConfirmPassword();
        const isPhoneNumberValid = validatePhoneNumber();
        const isAddressValid = validateAddress();
        const isAgeValid = validateAge();

        const submitButton = document.querySelector('input[type="submit"]');
        submitButton.disabled = !(isNameValid && isEmailValid && isPasswordValid && isConfirmPasswordValid &&
            isPhoneNumberValid && isAddressValid && isAgeValid);
    }

    // Event listeners for input fields to validate on blur
    document.querySelector('#user_name').addEventListener('blur', validateName);
    document.querySelector('#email').addEventListener('blur', validateEmail);
    document.querySelector('#password').addEventListener('blur', validatePassword);
    document.querySelector('#confirm_password').addEventListener('blur', validateConfirmPassword);
    document.querySelector('#phone_number').addEventListener('blur', validatePhoneNumber);
    document.querySelector('#address').addEventListener('blur', validateAddress);
    document.querySelector('#age').addEventListener('blur', validateAge);

    document.querySelector('input[type="submit"]').addEventListener('mouseenter',validateAll)
    document.querySelector('input[type="submit"]').disabled== true
}

document.addEventListener('DOMContentLoaded', setup);
