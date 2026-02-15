// feat(idor): add insecure direct object reference endpoint
const express = require('express');
const app = express();

const users = {
    1: { name: 'Alice', secret: 'AliceSecret123' },
    2: { name: 'Bob', secret: 'BobSecret456' }
};

app.get('/', (req, res) => {
    res.send(`Logged in as Alice. <a href="/api/user/1">View my profile</a>`);
});

// VULNERABLE: No authorization check to ensure the user requesting the resource is the owner
app.get('/api/user/:id', (req, res) => {
    const user = users[req.params.id];
    if (user) {
        res.json(user);
    } else {
        res.status(404).send('Not found');
    }
});

app.listen(5009, '0.0.0.0', () => console.log('Listening on port 5009'));
