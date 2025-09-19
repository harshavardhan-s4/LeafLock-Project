// 🔐 Vault: Add Entry
const vaultForm = document.getElementById("vault-form");
if (vaultForm) {
  vaultForm.addEventListener("submit", async function (e) {
    e.preventDefault();
    const label = document.getElementById("label").value;
    const username = document.getElementById("username").value;
    const password = document.getElementById("password").value;

    await fetch("/add_entry", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ label, username, password })
    });

    location.reload();
  });
}

// 🔐 Vault: Delete Entry
async function deleteEntry(label) {
  await fetch("/delete_entry", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ label })
  });

  location.reload();
}

// ⚙️ Generator: Create Password
const generateForm = document.getElementById("generate-form");
if (generateForm) {
  generateForm.addEventListener("submit", async function (e) {
    e.preventDefault();
    const length = parseInt(document.getElementById("length").value);
    const use_upper = document.getElementById("upper").checked;
    const use_digits = document.getElementById("digits").checked;
    const use_symbols = document.getElementById("symbols").checked;

    const response = await fetch("/generate_password", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ length, use_upper, use_digits, use_symbols })
    });

    const data = await response.json();
    document.getElementById("generated-password").innerText = "🔑 " + data.password;
  });
}

// 📊 Strength Checker: Evaluate Password
const checkForm = document.getElementById("check-form");
if (checkForm) {
  checkForm.addEventListener("submit", async function (e) {
    e.preventDefault();
    const username = document.getElementById("username").value;
    const password = document.getElementById("password").value;

    const response = await fetch("/check_password", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ username, password })
    });

    const data = await response.json();
    document.getElementById("strength-result").innerText = "Strength: " + data.strength;

    const feedbackList = document.getElementById("feedback-list");
    feedbackList.innerHTML = "";
    data.feedback.forEach(item => {
      const li = document.createElement("li");
      li.textContent = item;
      feedbackList.appendChild(li);
    });
  });
}

