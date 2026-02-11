// feat(csrf): add transfer funds endpoint vulnerable to csrf
const express = require('express');
const cookieParser = require('cookie-parser');
const app = express();

app.use(express.urlencoded({ extended: true }));
app.use(cookieParser());

// Simulation of a session-based session storage
let userEmail = "victim@example.com";

app.get('/', (req, res) => {
    // VULNERABLE: Form lacks CSRF tokens
    res.send(`
        <html>
        <head><title>GlassHouse - CSRF Lab</title></head>
        <body>
            <h1>Account Settings</h1>
            <p>Current Email: <strong>${userEmail}</strong></p>
            <hr>
            <h3>Update Email</h3>
            <form action="/update-email" method="POST">
                <input type="email" name="email" placeholder="new-email@example.com" required />
                <button type="submit">Update Account</button>
            </form>
            <p><small>In a real attack, this form would be submitted from a malicious site without your knowledge.</small></p>
        </body>
        </html>
    `);
});

app.post('/update-email', (req, res) => {
    // SECURITY FLAW: No validation of the request source or CSRF token
    if (req.body.email) {
        userEmail = req.body.email;
        res.send(`<h1>Success!</h1><p>Email updated to ${userEmail}.</p><a href="/">Return Home</a>`);
    } else {
        res.status(400).send("Invalid Request");
    }
});

const PORT = 5007;
app.listen(PORT, '0.0.0.0', () => console.log(`CSRF Vulnerable App listening on port ${PORT}`));
