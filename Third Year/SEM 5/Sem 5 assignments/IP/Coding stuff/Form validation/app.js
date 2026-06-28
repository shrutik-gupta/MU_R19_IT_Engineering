function validateForm() {
    const name = document.getElementById('name').value;
    const surname = document.getElementById('surname').value;
    const email = document.getElementById('email').value;
    const password = document.getElementById('password').value;
    const verify = document.getElementById('verify').value;

    const nameError = document.getElementById('nameError');
    const surnameError = document.getElementById('surnameError');
    const emailError = document.getElementById('emailError');
    const passwordError = document.getElementById('passwordError');
    const verifyError = document.getElementById('verifyError');

    let valid = true;

    nameError.innerHTML = '';
    surnameError.innerHTML = '';
    emailError.innerHTML = '';
    passwordError.innerHTML = '';
    verifyError.innerHTML = '';

    const namePattern = /^[A-Za-z]+$/;
    if (name === "") {
        nameError.innerHTML = "First Name is required.";
        valid = false;
    }
    else if(!namePattern.test(name)){
        nameError.innerHTML = "Please enter a valid first name.";
    }

    if (surname === "") {
        surnameError.innerHTML = "Last Name is required.";
        valid = false;
    }
    else if(!namePattern.test(surname)){
        surnameError.innerHTML = "Please enter a valid last name.";
    }

    const emailPattern = /^[a-zA-Z0-9._-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,6}$/;
    if (email === "") {
        emailError.innerHTML = "Email is required.";
        valid = false;
    } else if (!emailPattern.test(email)) {
        emailError.innerHTML = "Please enter a valid email address.";
        valid = false;
    }

    if (password === "") {
        passwordError.innerHTML = "Password is required.";
        valid = false;
    } else if (password.length < 6) {
        passwordError.innerHTML = "Password must be at least 6 characters.";
        valid = false;
    }

    if(verify!==password) {
        verifyError.innerHTML = "Passwords do not match.";
        valid = false;
    }

    return valid;
}
