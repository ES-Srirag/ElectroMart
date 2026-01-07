function signup_validation() {

    let username = document.signupForm.username.value.trim();
    let email = document.signupForm.email.value.trim();
    let password = document.signupForm.password.value;
    let confirmPassword = document.signupForm.confirmPassword.value;

    if (username == "" || username == null) {
        alert("Username cannot be blank!");
        return false;
    }
    else if (email == "" || email == null) {
        alert("Email cannot be blank!");
        return false;
    }
    else if (!email.includes("@") || !email.includes(".")) {
        alert("Enter a valid email address!");
        return false;
    }
    else if (password == "" || password == null) {
        alert("Password cannot be blank!");
        return false;
    }
    else if (confirmPassword == "" || confirmPassword == null) {
        alert("Confirm Password cannot be blank!");
        return false;
    }
    else if (password.length < 6) {
        alert("Password must be at least 6 characters!");
        return false;
    }
    else if (password !== confirmPassword) {
        alert("Passwords do not match!");
        return false;
    }

    return true;
}

document.getElementById("passwordToggle").addEventListener("click", function () {
    let passwordField = document.getElementById("password");
    passwordField.type = passwordField.type === "password" ? "text" : "password";
});

document.getElementById("confirmPasswordToggle").addEventListener("click", function () {
    let confirmField = document.getElementById("confirmPassword");
    confirmField.type = confirmField.type === "password" ? "text" : "password";
});

function signin_validation() {

    let username = document.signinForm.username.value.trim();
    let password = document.signinForm.password.value;

    if (username === "") {
        alert("Username cannot be blank!");
        return false;
    }
    else if (password === "") {
        alert("Password cannot be blank!");
        return false;
    }

    return true;
}