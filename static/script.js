function setSize(size) {
    document.getElementById("size").value = size;
}

async function compareSorts() {

    const size = Number(
        document.getElementById("size").value
    );

    const status = document.getElementById("status");
    const button = document.getElementById("compareBtn");

    if (!Number.isInteger(size) ||
        size < 1 || size > 100000) {
        status.innerText = "Enter a valid array size.";
        return;
    }

    button.disabled = true;

    status.innerText = size === 100000
        ? "Sorting... This may take several minutes or longer."
        : "Comparing algorithms... Please wait.";

    try {
        const response = await fetch("/compare", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ size: size })
        });

        const data = await response.json();

        if (!response.ok) {
            status.innerText = data.error;
            return;
        }

        document.getElementById("results").innerHTML += `
            <tr>
                <td>${data.size.toLocaleString()}</td>
                <td>${data.bubble_time.toFixed(9)}</td>
                <td>${data.merge_time.toFixed(9)}</td>
                <td>${data.speedup}x</td>
            </tr>
        `;

        document.getElementById("original").innerText =
            data.original.join(", ");

        document.getElementById("sorted").innerText =
            data.sorted.join(", ");

        status.innerText = data.correct
            ? "Comparison completed successfully!"
            : "Sorting results do not match.";

    } catch (error) {
        status.innerText = "Unable to connect to server.";
    } finally {
        button.disabled = false;
    }
}

function clearResults() {
    document.getElementById("results").innerHTML = "";
    document.getElementById("original").innerText = "-";
    document.getElementById("sorted").innerText = "-";
    document.getElementById("status").innerText = "";
}