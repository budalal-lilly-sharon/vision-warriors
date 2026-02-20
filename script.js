document.addEventListener("DOMContentLoaded", function () {

    const button = document.getElementById("analyzeBtn");

    button.addEventListener("click", async function (event) {

        event.preventDefault();   // 🔥 THIS STOPS PAGE REFRESH

        const file = document.getElementById("imageUpload").files[0];
        const gender = document.getElementById("gender").value;
        const result = document.getElementById("result");
        const loading = document.getElementById("loading");

        if (!file || !gender) {
            alert("Upload image and select gender");
            return;
        }

        let formData = new FormData();
        formData.append("file", file);
        formData.append("gender", gender);

        loading.classList.remove("hidden");
        result.innerHTML = "";

        try {
            const response = await fetch("http://127.0.0.1:8000/recommend", {
                method: "POST",
                body: formData
            });

            const data = await response.json();

            loading.classList.add("hidden");

            result.innerHTML = `
                <h3>Skin Tone: ${data.skin_tone}</h3>
                <p>${data.recommendation}</p>
            `;
        } catch (error) {
            loading.classList.add("hidden");
            result.innerHTML = "Error connecting to backend!";
            console.log(error);
        }
    });

});