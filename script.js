async function check() {
    const text = document.getElementById("input").value;

    const res = await fetch("/analyze", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ text: text })
    });

    const data = await res.json();

    document.getElementById("result").innerHTML =
        "Verdict: " + data.verdict + "<br>" +
        "Risk: " + data.risk + "<br>" +
        "Score: " + data.score + "<br>" +
        "Keywords: " + data.keywords.join(", ");
}