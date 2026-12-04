let token = sessionStorage.getItem("token");
let email = sessionStorage.getItem("email");
let role = "";


async function api(url, method = "GET", data = null) {
    const headers = {
        "Content-Type": "application/json"
    };

    if (token) {
        headers.Authorization = "Bearer " + token;
    }

    const response = await fetch(url, {
        method: method,
        headers: headers,
        body: data ? JSON.stringify(data) : null
    });

    if (response.status === 401) {
        logout();
        throw new Error("Необходимо войти в аккаунт");
    }

    if (response.status === 403) {
        throw new Error("Недостаточно прав доступа (403)");
    }

    if (response.status === 429) {
        throw new Error("Слишком много запросов (429)");
    }

    if (!response.ok) {
        throw new Error("Ошибка запроса: " + response.status);
    }

    return await response.json();
}


async function register() {
    try {
        await api("/auth/register", "POST", {
            email: document.getElementById("email").value,
            password: document.getElementById("password").value
        });

        document.getElementById("auth-message").textContent =
            "Регистрация успешна! Теперь войдите в аккаунт.";

    } catch (error) {
        document.getElementById("auth-message").textContent =
            "Ошибка регистрации. " + error.message;
    }
}


async function login() {
    const form = new URLSearchParams();

    email = document.getElementById("email").value;

    form.append("username", email);
    form.append("password",
        document.getElementById("password").value);

    try {
        const response = await fetch("/auth/login", {
            method: "POST",
            body: form
        });

        if (response.status === 429) {
            throw new Error(
                "Слишком много попыток входа. Повторите через минуту (429)."
            );
        }

        if (!response.ok) {
            throw new Error("Неверная почта или пароль");
        }

        const data = await response.json();

        token = data.access_token;

        sessionStorage.setItem("token", token);
        sessionStorage.setItem("email", email);

        await openDashboard();

    } catch (error) {
        document.getElementById("auth-message").textContent =
            error.message;
    }
}


async function openDashboard() {
    try {
        const user = await api("/auth/me");

        email = user.email;
        role = user.role;

        document.getElementById("profile-email").textContent =
            email;

        document.getElementById("profile-role").textContent =
            role === "admin" ? "Администратор" : "Пользователь";

        document.getElementById("admin-button").hidden =
            role !== "admin";

        document.getElementById("auth-section").hidden = true;
        document.getElementById("dashboard").hidden = false;

        showPage("home");
        await loadData();

    } catch (error) {
        alert(error.message);
    }
}


function showPage(name) {
    if (name === "admin" && role !== "admin") {
        alert("Недостаточно прав доступа");
        return;
    }

    document.querySelectorAll(".page").forEach(page => {
        page.hidden = true;
    });

    document.getElementById(name).hidden = false;

    if (name === "admin") {
        loadUsers();
    }
}


function logout() {
    sessionStorage.removeItem("token");
    sessionStorage.removeItem("email");
    location.reload();
}


async function loadData() {
    try {
        const pets = await api("/pets/");
        const documents = await api("/documents/");

        document.getElementById("pets-count").textContent =
            pets.length;

        document.getElementById("documents-count").textContent =
            documents.length;

        const petsList = document.getElementById("pets-list");
        const documentsList = document.getElementById("documents-list");
        const select = document.getElementById("document-pet");

        petsList.innerHTML = "";
        documentsList.innerHTML = "";
        select.innerHTML = "";

        pets.forEach(pet => {
            addCard(
                petsList,
                pet.name,
                pet.species + " · " + pet.breed
            );

            const option = document.createElement("option");

            option.value = pet.id;
            option.textContent = pet.name;

            select.appendChild(option);
        });

        documents.forEach(doc => {
            const pet = pets.find(p => p.id === doc.pet_id);

            addCard(
                documentsList,
                doc.title,
                doc.document_type + " · " + (pet ? pet.name : ""),
                doc.description
            );
        });

    } catch (error) {
        alert(error.message);
    }
}


function addCard(container, title, subtitle, description = "") {
    const card = document.createElement("div");
    card.className = "card";

    const heading = document.createElement("h3");
    heading.textContent = title;

    const text = document.createElement("p");
    text.textContent = subtitle;

    const details = document.createElement("p");
    details.textContent = description;

    card.append(heading, text, details);
    container.appendChild(card);
}


async function addPet() {
    const name = document.getElementById("pet-name");
    const species = document.getElementById("pet-species");
    const breed = document.getElementById("pet-breed");

    if (!name.value.trim() || !species.value.trim()) {
        alert("Введите кличку и вид животного");
        return;
    }

    try {
        await api("/pets/", "POST", {
            name: name.value,
            species: species.value,
            breed: breed.value
        });

        name.value = "";
        species.value = "";
        breed.value = "";

        await loadData();

    } catch (error) {
        alert(error.message);
    }
}


async function addDocument() {
    const title = document.getElementById("document-title");
    const description = document.getElementById("document-description");
    const petId = document.getElementById("document-pet").value;

    if (!title.value.trim() || !petId) {
        alert("Выберите питомца и введите название документа");
        return;
    }

    try {
        await api("/documents/", "POST", {
            title: title.value,
            document_type: document.getElementById("document-type").value,
            description: description.value,
            pet_id: Number(petId)
        });

        title.value = "";
        description.value = "";

        await loadData();

    } catch (error) {
        alert(error.message);
    }
}


async function loadUsers() {
    const usersList = document.getElementById("users-list");

    usersList.innerHTML = "";

    try {
        const users = await api("/admin/users");

        document.getElementById("users-count").textContent =
            users.length;

        users.forEach(user => {
            addCard(
                usersList,
                user.email,
                user.role === "admin"
                    ? "Администратор"
                    : "Пользователь",
                "ID пользователя: " + user.id
            );
        });

    } catch (error) {
        usersList.textContent = error.message;
    }
}


async function checkAdminAccess() {
    const message = document.getElementById("access-message");

    try {
        await api("/admin/users");

        message.textContent =
            "Доступ разрешён (200). У вас есть права администратора.";

        message.style.color = "green";

    } catch (error) {
        message.textContent = error.message;
        message.style.color = "red";
    }
}


if (token) {
    openDashboard();
}