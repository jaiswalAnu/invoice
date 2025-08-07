function uploadInvoice() {
  const fileInput = document.getElementById("fileInput");
  const formData = new FormData();
  formData.append("file", fileInput.files[0]);

  fetch("http://localhost:8000/invoices", {
    method: "POST",
    body: formData,
  })
    .then(response => response.json())
    .then(data => {
      document.getElementById("result").innerText = JSON.stringify(data.extracted_data, null, 2);
    });
}
