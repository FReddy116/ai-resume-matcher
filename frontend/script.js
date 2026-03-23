async function matchResumes() {
    const jdText = document.getElementById("jobDescription").value;
    const resumeFiles = document.getElementById("resumes").files;

    if (!jdText) {
        alert("Please enter job description");
        return;
    }

    if (resumeFiles.length === 0) {
        alert("Please upload resumes");
        return;
    }

    const formData = new FormData();
    formData.append("job_description", jdText);

    for (let i = 0; i < resumeFiles.length; i++) {
        formData.append("resumes", resumeFiles[i]);
    }

    document.getElementById("loading").classList.remove("hidden");
    document.getElementById("results").innerHTML = "";

    try {
        const response = await fetch("http://127.0.0.1:5000/match-resumes", {
            method: "POST",
            body: formData
        });

        const data = await response.json();

        document.getElementById("loading").classList.add("hidden");

        if (data.status === "success") {
            displayResults(data.results);
        } else {
            alert("Error: " + data.message);
        }

    } catch (error) {
        document.getElementById("loading").classList.add("hidden");
        alert("Something went wrong");
        console.error(error);
    }
}

function displayResults(results) {
    const resultsDiv = document.getElementById("results");

    if (results.length === 0) {
        resultsDiv.innerHTML = "<p>No results found</p>";
        return;
    }

    let html = "<h2>Top Matches</h2>";

    results.forEach((item, index) => {
        html += `
            <div class="result-card">
                <strong>${index + 1}. ${item.resume}</strong><br>
                Score: ${item.score.toFixed(2)}
            </div>
        `;
    });

    resultsDiv.innerHTML = html;
}