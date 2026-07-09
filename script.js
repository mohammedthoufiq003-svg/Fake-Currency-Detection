// Preview uploaded image

const fileInput = document.querySelector("input[type='file']");

if(fileInput){

fileInput.addEventListener("change", function(){

const file=this.files[0];

if(file){

alert("Image Selected Successfully!");

}

});

}
