let userData = {
    skin: "",
    style: ""
};

function nextStep(skinType) {
    userData.skin = skinType;

    const container = document.getElementById('quiz-container');
    container.innerHTML = `
        <div id="style-step">
            <p class="quiz-question">¿Qué estilo de corte te define?</p>
            <div class="quiz-options">
                <button class="option-btn" onclick="showResult('luxury')">LUXURY STREETWEAR</button>
                <button class="option-btn" onclick="showResult('cyberpunk')">CYBERPUNK</button>
                <button class="option-btn" onclick="showResult('minimal')">MINIMAL ELITE</button>
                <button class="option-btn" onclick="showResult('oversized')">OVERSIZED FASHION</button>
            </div>
        </div>
    `;
}

function showResult(styleType) {
    userData.style = styleType;
    const container = document.getElementById('quiz-container');

    let recomendacion = "";

    if(userData.skin === 'clara') {
        recomendacion = "Te quedarán mejor tonos plata, negro mate y azul eléctrico con acabados refractivos.";
    } else if(userData.skin === 'morena') {
        recomendacion = "Destaca tu outfit con tonos tierra quemada, blanco crudo y acentos verde neón industrial.";
    } else {
        recomendacion = "Impacta con contrastes blanco puro, cromo brillante y naranja de alta visibilidad.";
    }

    container.innerHTML = `
        <div class="result-step">
            <p class="section-tag">// NERV MATTE ASSISTANT RESULT</p>
            <p class="quiz-question" style="color: #ccff00;">RECOMENDACIÓN DE STYLING</p>
            <p style="font-size: 1.2rem; line-height: 1.6; margin-bottom: 30px; max-width: 600px; margin-left: auto; margin-right: auto;">
                "${recomendacion} Basado en tu preferencia por el estilo <strong>${styleType.toUpperCase()}</strong>, te sugerimos nuestras piezas seleccionadas del archivo inferior."
            </p>
            <button class="option-btn" onclick="resetQuiz()">REPETIR ANÁLISIS</button>
        </div>
    `;
}

function resetQuiz() {
    const container = document.getElementById('quiz-container');
    container.innerHTML = `
        <div id="question-step">
            <p class="quiz-question">¿Cuál es tu tono de piel?</p>
            <div class="quiz-options">
                <button class="option-btn" onclick="nextStep('clara')">CLARA</button>
                <button class="option-btn" onclick="nextStep('morena')">MORENA</button>
                <button class="option-btn" onclick="nextStep('oscura')">OSCURA</button>
            </div>
        </div>
    `;
}