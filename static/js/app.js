// Function to handle chat messages
function appendChatMessage(sender, message) {
    const chatbox = document.getElementById('chatbox');
    const msgDiv = document.createElement('div');
    msgDiv.innerHTML = `<strong>${sender}: </strong>${message}`;
    chatbox.appendChild(msgDiv);
}

// Function to start recording
let mediaRecorder;
let chunks = [];
async function startRecording() {
    const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
    mediaRecorder = new MediaRecorder(stream);

    mediaRecorder.ondataavailable = (e) => {
        if (e.data.size > 0) {
            chunks.push(e.data);
        }
    };

    mediaRecorder.onstop = () => {
        const blob = new Blob(chunks, { type: 'audio/wav' });
        chunks = [];
        const audioUrl = URL.createObjectURL(blob);

        // Display audio player
        const audioElement = document.createElement('audio');
    audioElement.controls = true;
    audioElement.style.marginTop = '10px';
    document.getElementById('chatbox').appendChild(audioElement);
    audioElement.src = audioUrl;
        // Send audio to the Flask server for processing
        sendAudioToServer(blob);
    };

    mediaRecorder.start();
    document.getElementById('startButton').disabled = true;
    document.getElementById('stopButton').disabled = false;
}

// Function to stop recording
function stopRecording() {
    if (mediaRecorder && mediaRecorder.state !== 'inactive') {
        mediaRecorder.stop();
        document.getElementById('startButton').disabled = false;
        document.getElementById('stopButton').disabled = true;
    }
}
function uploadAudio() {
    const fileInput = document.getElementById('fileInput');
    const file = fileInput.files[0];

    if (!file) {
        alert('Please select an audio file.');
        return;
    }
    const audioElement = document.createElement('audio');
    audioElement.controls = true;
    audioElement.style.marginTop = '10px';
    document.getElementById('chatbox').appendChild(audioElement);

    const audioUrl = URL.createObjectURL(file);
    audioElement.src = audioUrl;

    // Send the uploaded audio to the Flask server for processing
    sendAudioToServer(file);
}

// Function to send audio
async function sendAudioToServer(file) {
    const formData = new FormData();
    formData.append('audio', file, file.name);
    console.log(file.name)
    
   
    const response = await fetch('/process_audio', {
        method: 'POST',
        body: formData,
    });

    if (response.ok) {
        const reply = await response.text();
        appendChatMessage('Bot  ', reply);
    } else {
        appendChatMessage('System  ', 'Error processing audio. Please try again.');
    }
}
