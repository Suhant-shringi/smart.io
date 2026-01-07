const API = "http://127.0.0.1:8000";

function addUser() {
  const name = document.getElementById("name").value;
  const email = document.getElementById("email").value;
  const age = document.getElementById("age").value;

  fetch(`${API}/users`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ name, email, age })
  })
  .then(res => res.json())
  .then(data => {
    document.getElementById("msg").innerText = data.message;
    loadUsers();
  });
}

function loadUsers() {
  fetch(`${API}/users`)
    .then(res => res.json())
    .then(users => {
      const list = document.getElementById("userList");
      list.innerHTML = "";

      if (users.length === 0) {
        list.innerText = "No data available";
        return;
      }

      users.forEach(user => {
        const div = document.createElement("div");
        div.className = "user-card";
        div.innerHTML = `
          <p><b>Name:</b> ${user.name}</p>
          <p><b>Email:</b> ${user.email}</p>
          <p><b>Age:</b> ${user.age}</p>
          <button onclick="deleteUser('${user.email}')">Delete</button>
        `;
        list.appendChild(div);
      });
    });
}

function deleteUser(email) {
  fetch(`${API}/users/${email}`, {
    method: "DELETE"
  })
  .then(res => res.json())
  .then(data => {
    document.getElementById("msg").innerText = data.message;
    loadUsers();
  });
}

loadUsers();
