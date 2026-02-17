// feat(auth): add jwt authentication with weak secret key
const express = require('express');
const app = express();
const jwt = require('jsonwebtoken');

// VULNERABLE: Weak secret key
const SECRET_KEY = '12345';

app.get('/login', (req, res) => {
    // Normally would check username/password
    const token = jwt.sign({ user: 'guest', role: 'user' }, SECRET_KEY);
    res.send(`Logged in as guest. Token: ${token} <br> <a href="/admin?token=${token}">Go to admin panel</a>`);
});

app.get('/admin', (req, res) => {
    try {
        const decoded = jwt.verify(req.query.token, SECRET_KEY);
        if (decoded.role === 'admin') {
            res.send('Welcome Admin! Secret Data: 42');
        } else {
            res.send('Access Denied. You are not admin.');
        }
    } catch(err) {
        res.send('Invalid token');
    }
});

app.listen(5010, '0.0.0.0', () => console.log('Listening on port 5010'));
