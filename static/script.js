document.addEventListener("DOMContentLoaded", () => {
  console.log("DOM cargado y listo");

  // === Formularios ===
  const formCel = document.getElementById("form-celulares");
  const formCli = document.getElementById("form-clients");
  const formSup = document.getElementById("form-supplier");

  // === CELULARES ===
  if (formCel) {
    formCel.addEventListener("submit", function (e) {
      e.preventDefault();

      const id = document.getElementById("id").value;
      const marca = document.getElementById("marca").value;
      const precio = parseFloat(document.getElementById("precio").value);

      fetch("/celulares", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ id, marca, precio }),
      })
        .then((response) => {
          if (!response.ok) throw new Error("Error creating cellphone");
          return response.json();
        })
        .then(() => {
          alert("Cellphone added successfully");
          formCel.reset();
          loadCelulares();
        })
        .catch((error) => console.error(error));
    });
  }

  function loadCelulares() {
    fetch("/celulares")
      .then((res) => res.json())
      .then((data) => {
        const lista = document.getElementById("Cel-list");
        lista.innerHTML = "";
        if (data.length === 0) {
          lista.innerHTML = "<li>No cellphones registered.</li>";
          return;
        }
        data.forEach((cel) => {
          const li = document.createElement("li");
          li.innerHTML = `${cel.id} - ${cel.marca}: $${cel.precio} <button onclick = "deleteCelular('${cel.id}')">Delete</button>`;
          lista.appendChild(li);
        });
      })
      .catch((err) => console.error("Error loading cellphones:", err));
  }

  window.deleteCelular = function (id) {
    if (!confirm("Are you sure you want to delete this cellphone?")) return;

    fetch(`/celulares/${id}`, { method: "DELETE" })
      .then((res) => {
        if (!res.ok) throw new Error("Error deleting cellphone");
        return res.json();
      })
      .then(() => {
        alert("Cellphone deleted successfully");
        loadCelulares();
      })
      .catch((error) => console.error("Error:", error));
  };

  // === CLIENTES ===
  if (formCli) {
    formCli.addEventListener("submit", function (e) {
      e.preventDefault();

      const id = document.getElementById("id-client").value;
      const nombre = document.getElementById("nombre-client").value;
      const telefono = document.getElementById("telefono-client").value;

      fetch("/clientes", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ id, nombre, telefono }),
      })
        .then((r) => r.json())
        .then(() => {
          alert("Client added successfully");
          formCli.reset();
          loadClientes();
        })
        .catch((err) => console.error("Error  creating the client:", err));
    });
  }

  function loadClientes() {
    fetch("/clientes")
      .then((r) => r.json())
      .then((data) => {
        const list = document.getElementById("client-list");
        list.innerHTML = "";
        if (data.length === 0) {
          list.innerHTML = "<li>No clients registered.</li>";
          return;
        }
        data.forEach((c) => {
          const li = document.createElement("li");
          li.innerHTML = `${c.id} - ${c.nombre}: ${c.telefono} <button onclick="deleteClient('${c.id}')">Delete</button>`;
          list.appendChild(li);
        });
      })
      .catch((err) => console.error("Error loading clients:", err));
  }

  window.deleteClient = function (id) {
    if (!confirm("Are you sure you want to delete this client?")) return;

    fetch(`/clientes/${id}`, { method: "DELETE" })
      .then((res) => {
        if (!res.ok) throw new Error("Error deleting client");
        return res.json();
      })
      .then(() => {
        alert("Client was deleted successfully");
        loadClientes();
      })
      .catch((err) => console.error("Error:", err));
  };

  // === PROVEEDORES ===
  if (formSup) {
    formSup.addEventListener("submit", function (e) {
      e.preventDefault();

      const id = document.getElementById("id-supplier").value;
      const nombre = document.getElementById("nombre-supplier").value;
      const telefono = document.getElementById("telefono-supplier").value;

      fetch("/proveedores", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ id, nombre, telefono }),
      })
        .then((r) => r.json())
        .then(() => {
          alert("Supplier was added succesfully");
          formSup.reset();
          loadSupplier();
        })
        .catch((err) => console.error("Error creating supplier:", err));
    });
  }

  function loadSupplier() {
    fetch("/proveedores")
      .then((r) => r.json())
      .then((data) => {
        const list = document.getElementById("supplier-list");
        list.innerHTML = "";
        if (data.length === 0) {
          list.innerHTML = "<li>No suppliers registered.</li>";
          return;
        }
        data.forEach((p) => {
          const li = document.createElement("li");
          li.innerHTML = `${p.id} - ${p.nombre}: ${p.telefono} <button onclick="deleteSupplier('${p.id}')">Delete</button>`;
          list.appendChild(li);
        });
      })
      .catch((err) => console.error("Error loading suppliers:", err));
  }

  window.deleteSupplier = function (id) {
    if (!confirm("Are you sure you want to delete this supplier?")) return;

    fetch(`/proveedores/${id}`, { method: "DELETE" })
      .then((res) => {
        if (!res.ok) throw new Error("Error deleting supplier");
        return res.json();
      })
      .then(() => {
        alert("Supplier was deleted successfully");
        loadSupplier();
      })
      .catch((err) => console.error("Error:", err));
  };

  // === CARGAR TODO AL INICIO ===
  loadCelulares();
  loadClientes();
  loadSupplier();
});
