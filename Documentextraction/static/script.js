document.getElementById("uploadForm").addEventListener("submit", async (e) => {
  e.preventDefault();

  const files = document.getElementById("fileInput").files;
  if (!files.length) return alert("Please select at least one file.");

  document.getElementById("loading").style.display = "block";
  document.getElementById("result").innerHTML = "";

  const formData = new FormData();
  for (const file of files) formData.append("files", file);

  const response = await fetch("/extract", {
    method: "POST",
    body: formData
  });

  const data = await response.json();
  document.getElementById("loading").style.display = "none";

  if (data.results) {
    data.results.forEach(res => {
      const div = document.createElement("div");
      div.innerHTML = `<h3>${res.filename}</h3><pre>${res.text || 'No text found'}</pre>`;
      document.getElementById("result").appendChild(div);
    });
  } else {
    document.getElementById("result").innerText = "Error extracting text.";
  }
});
