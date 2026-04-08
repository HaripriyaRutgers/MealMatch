async function getRecommendations() {
    console.log("Button clicked");  // ADD THIS

    const diet = document.getElementById("diet").value;
    const allergy = document.getElementById("allergy").value;
    const calories = document.getElementById("calories").value;
    const cuisine = document.getElementById("cuisine").value;

    const response = await fetch("/recommend", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ diet, allergy, calories, cuisine })
    });

    const text = await response.text();
    console.log("RAW RESPONSE:", text);

    const data = JSON.parse(text);

    console.log("Response received"); // ADD THIS

    console.log(data); // ADD THIS

    const results = document.getElementById("results");
    results.innerHTML = "";

    data.forEach(item => {
        const li = document.createElement("li");
        li.textContent = `${item.name} | ${item.cuisine} | ${item.calories} cal | ${item.recipe}`;
        results.appendChild(li);
    });
}