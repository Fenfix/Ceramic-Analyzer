const uploadBtn = document.getElementById("uploadBtn");
const imageInput = document.getElementById("imageInput");
const analyzeBtn = document.getElementById("analyzeBtn");
const result = document.getElementById("result");
const loading = document.getElementById("loading");
 
 
uploadBtn.addEventListener("click", function () {
    imageInput.click();
});
 
imageInput.addEventListener("change", function (event) {
    const file = event.target.files[0];
    const preview = document.getElementById("preview");
 
    result.innerText = "";
    result.style.display = "none";
 
    if (file) {
        preview.src = URL.createObjectURL(file);
        preview.style.display = "block";
        analyzeBtn.style.display = "block";
 
    }
});
 
analyzeBtn.addEventListener("click", function () {
    const file = imageInput.files[0];
   
    result.innerText = "";
    result.style.display = "block";
    loading.style.display = "block";
   
    if (!file) {
        alert("Please upload an image first.");
        return;
    }
    const formData = new FormData();
    formData.append("image", file);
 
    fetch("/analyze", {
       method: "POST",
       body: formData
    })
 
    .then(response => response.text())
    .then(data => {
        const resultDiv = document.getElementById("result");
        resultDiv.innerText = data;

        loading.style.display = "none";
    })
    .chatch(error => {
        console.error("Error:", error);
    });
 
});