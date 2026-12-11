
document.getElementById("predictionForm")
.addEventListener("submit", async function(e) {

    e.preventDefault();

    const formData = new FormData(this);
    const data = {};

    formData.forEach((value, key) => {
        data[key] = parseFloat(value);
    });

    const resultDiv = document.getElementById("resultDiv");

    try {
        const response = await fetch("/predict", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(data)
        });

        const result = await response.json();

        console.log("Backend Response:", result);

        if (!response.ok) {
            throw new Error(result.error || "Prediction failed");
        }

        if (!result.prediction) {
            throw new Error("Prediction key missing in JSON response");
        }

        resultDiv.innerText =
            "Predicted Category: " + result.prediction;

        resultDiv.className = "result " + result.prediction;
        resultDiv.style.display = "block";

    } catch (error) {
        console.error(error);
        alert("Error: " + error.message);
    }
});
