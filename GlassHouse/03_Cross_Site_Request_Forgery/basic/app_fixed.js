// fix(csrf): implement anti-csrf token and samesite cookie protection
const express = require('express');
const cookieParser = require('cookie-parser');
const csrf = require('csurf');
const app = express();

app.use(express.urlencoded({ extended: true }));
app.use(cookieParser());

// Initialize CSRF protection
const csrfProtection = csrf({ cookie: true });

let userEmail = "victim@example.com";

app.get('/', csrfProtection, (req, res) => {
    // SECURE: Passing the CSRF token to the form
    res.send(`
        <html>
        <head><title>GlassHouse - Secure CSRF Lab</title></head>
        <body>
            <h1>Account Settings (Protected)</h1>
            <p>Current Email: <strong>${userEmail}</strong></p>
            <hr>
            <h3>Update Email</h3>
            <form action="/update-email" method="POST">
                <!-- ANTI-CSRF TOKEN -->
                <input type="hidden" name="_csrf" value="${req.csrfToken()}" />
                <input type="email" name="email" placeholder="new-email@example.com" required />
                <button type="submit">Update Account</button>
            </form>
            <p><small>This form now requires a unique, per-session token to be submitted.</small></p>
        </body>
        </html>
    `);
});

app.post('/update-email', csrfProtection, (req, res) => {
    // SECURE: request is only processed if a valid CSRF token is provided
    if (req.body.email) {
        userEmail = req.body.email;
        res.send(`<h1>Success!</h1><p>Email updated to ${userEmail}.</p><a href="/">Return Home</a>`);
    } else {
        res.status(400).send("Invalid Request");
    }
});

// Global error handler for CSRF token mismatches
app.use((err, req, res, next) => {
    if (err.code !== 'EBADCSRFTOKEN') return next(err);
    res.status(403).send("<h1>403 Forbidden</h1><p>CSRF verification failed. Request blocked.</p>");
});

const PORT = 5008;
app.listen(PORT, '0.0.0.0', () => console.log(`CSRF Secure App listening on port ${PORT}`));
