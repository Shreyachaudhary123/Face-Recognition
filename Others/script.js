const classifyButton = document.getElementById('classify-button');
const imageInput = document.getElementById('image-input');
const result = document.getElementById('result');

classifyButton.addEventListener('click', () => {
  // Make sure an image has been selected
  if (!imageInput.files[0]) {
    alert('Please select an image first.');
    return;
  }

  // Read the image file and convert it to a base64-encoded string
  const fileReader = new FileReader();
  fileReader.onload = (event) => {
    const base64Image = event.target.result;
  }})
    // Send the base64-encoded image to the server to classify
    //fetch('/classify', {
    //  method: 'POST',
    //  headers: {
        //'Content-Type
