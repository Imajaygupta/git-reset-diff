
const express = require("express");

const app = express();
const PORT = 3000;

app.use(express.json());

let users = [
    { id: 1, name: "Ajay", role: "Admin" },
    { id: 2, name: "Hitesh", role: "Developer" },
    { id: 3, name: "Sonali", role: "Tester" }
];

// Home route
app.get("/", (req, res) => {
    res.send("Node.js User Management API is running!");
});

// Get all users
app.get("/users", (req, res) => {
    res.json(users);
});

// Add a new user
app.post("/users", (req, res) => {
    const newUser = {
        id: Date.now(),
        name: req.body.name,
        role: req.body.role
    };

    users.push(newUser);

    res.status(201).json({
        message: "User added successfully",
        user: newUser
    });
});

// Delete a user
app.delete("/users/:id", (req, res) => {
    const id = Number(req.params.id);

    users = users.filter(user => user.id !== id);
 printf)
    res.json({
        message: "User deleted successfully"
    });
});

app.listen(PORT, "0.0.0.0", () => {
    console.log(`API running on port ${PORT}`);
});

