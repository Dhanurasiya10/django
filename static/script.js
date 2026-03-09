document.addEventListener('DOMContentLoaded', function() {
    const registerForm = document.getElementById('registerForm');
    const loginForm = document.getElementById('loginForm');

    if (registerForm) {
        registerForm.addEventListener('submit', function(e) {
            const password = document.getElementById('id_password1').value;
            const confirmPassword = document.getElementById('id_password2').value;
            const fields = registerForm.querySelectorAll('input[required]');
            
            let isValid = true;

            // Empty field validation
            fields.forEach(field => {
                if (!field.value.trim()) {
                    alert(`${field.name.replace('_', ' ')} is required.`);
                    isValid = false;
                    return;
                }
            });

            if (!isValid) {
                e.preventDefault();
                return;
            }

            // Password match validation
            if (password !== confirmPassword) {
                alert("Passwords do not match!");
                e.preventDefault();
            }
        });
    }

    if (loginForm) {
        loginForm.addEventListener('submit', function(e) {
            const identifier = document.querySelector('input[name="username"]').value;
            const password = document.querySelector('input[name="password"]').value;

            if (!identifier.trim() || !password.trim()) {
                alert("Username/Email and Password are required.");
                e.preventDefault();
            }
        });
    }

    // Handle Django messages as popups if needed
    const messages = document.querySelectorAll('.messages .error');
    messages.forEach(msg => {
        if (msg.textContent.includes("Invalid Password")) {
            alert("Invalid Password");
        }
    });
});
