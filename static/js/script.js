//console.log("quiz script loaded");
    document.getElementById("quiz-form").addEventListener("submit", async (e) => {
      e.preventDefault();
      const formData = Object.fromEntries(new FormData(e.target).entries());

      try {
        const response = await fetch("/quiz-response", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify(formData)
        });
        const data = await response.json();
        document.getElementById("output").textContent = JSON.stringify(data, null, 2);
        if (response.ok) {
  window.location.href = "/playlist-created.html"; // or "playlist-created.html"
}
      } catch (err) {
        document.getElementById("output").textContent = "Error: " + err;
      }
    });