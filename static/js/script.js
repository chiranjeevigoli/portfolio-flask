const text = ["Full Stack Developer", "Flask Developer", "ASIC Physical Design Engineer", "Problem Solver"];
let index = 0;
let charIndex = 0;
let currentText = "";
let isDeleting = false;

function type(){
    const typingElement = document.getElementById("typing")

    if (index >= text.length) index = 0;

    currentText = text[index];

    if (!isDeleting){
        typingElement.textContent = currentText.substring(0, charIndex++);
    }
    else{
        typingElement.textContent = currentText.substring(0, charIndex--);
    }

    if(!isDeleting && charIndex === currentText.length){
        isDeleting = true;
        setTimeout(type, 1000);
    }
    else if(isDeleting && charIndex === 0){
        isDeleting = false;
        index++;
        setTimeout(type, 200);
    }
    else{
        setTimeout(type, isDeleting ? 50 : 100);
    }
}

type();