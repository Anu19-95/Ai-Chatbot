// Voice input/output using Web Speech API

function startVoiceInput() {
    if (!('webkitSpeechRecognition' in window)) {
        alert('Voice recognition not supported');
        return;
    }
    let recognition = new webkitSpeechRecognition();
    recognition.lang = 'en-US';
    recognition.onresult = function(event) {
        let transcript = event.results[0][0].transcript;
        document.getElementById('message').value = transcript;
    };
    recognition.onerror = function(event) {
        alert('Voice recognition error: ' + event.error);
    };
    recognition.start();
}

// Voice output (text-to-speech)
window.speakText = function(text) {
    if (!('speechSynthesis' in window)) return;
    let utter = new SpeechSynthesisUtterance(text);
    utter.lang = 'en-US';
    speechSynthesis.speak(utter);
};