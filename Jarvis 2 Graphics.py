<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>Jarvis UI</title>
<style>
  @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@500&display=swap');

  body {
    margin: 0;
    background: #000;
    color: #00ff99;
    font-family: 'Orbitron', sans-serif;
    display: flex;
    flex-direction: column;
    height: 100vh;
    justify-content: center;
    align-items: center;
  }

  .jarvis-container {
    background: rgba(0, 255, 153, 0.05);
    border: 2px solid #00ff99;
    border-radius: 50%;
    width: 350px;
    height: 350px;
    position: relative;
    box-shadow:
      0 0 20px #00ff99,
      inset 0 0 40px #00ff99;
    overflow: hidden;
  }

  /* Outer rotating ring */
  .ring {
    position: absolute;
    top: 50%;
    left: 50%;
    width: 320px;
    height: 320px;
    margin: -160px;
    border: 2px solid #00ff99;
    border-radius: 50%;
    animation: rotate 20s linear infinite;
    opacity: 0.3;
  }

  /* Inner rotating ring (reverse direction) */
  .ring-inner {
    position: absolute;
    top: 50%;
    left: 50%;
    width: 260px;
    height: 260px;
    margin: -130px;
    border: 2px dashed #00ff99;
    border-radius: 50%;
    animation: rotateReverse 10s linear infinite;
    opacity: 0.2;
  }

  @keyframes rotate {
    from { transform: rotate(0deg);}
    to { transform: rotate(360deg);}
  }
  @keyframes rotateReverse {
    from { transform: rotate(360deg);}
    to { transform: rotate(0deg);}
  }

  .core {
    position: absolute;
    top: 50%;
    left: 50%;
    width: 120px;
    height: 120px;
    margin: -60px;
    background: #002211;
    border-radius: 50%;
    box-shadow: 0 0 30px #00ff99;
    display: flex;
    justify-content: center;
    align-items: center;
    font-size: 2.5rem;
    letter-spacing: 6px;
    user-select: none;
  }

  .display {
    margin-top: 40px;
    width: 90%;
    max-width: 700px;
    height: 150px;
    background: #00110a;
    border: 2px solid #00ff99;
    border-radius: 10px;
    color: #00ff99;
    font-family: monospace;
    font-size: 1.2rem;
    padding: 15px;
    overflow-y: auto;
    box-shadow: 0 0 15px #00ff99;
  }

  .input-area {
    margin-top: 30px;
    display: flex;
    justify-content: center;
    align-items: center;
    gap: 10px;
    width: 90%;
    max-width: 700px;
  }

  input[type="text"] {
    flex-grow: 1;
    font-size: 1.1rem;
    padding: 12px 15px;
    border-radius: 30px;
    border: 2px solid #00ff99;
    background: #00110a;
    color: #00ff99;
    outline: none;
    font-family: 'Orbitron', monospace;
    box-shadow: 0 0 8px #00ff99;
    transition: 0.3s ease;
  }
  input[type="text"]:focus {
    box-shadow: 0 0 15px #00ff99;
  }

  button {
    background: #00ff99;
    border: none;
    padding: 12px 25px;
    border-radius: 50px;
    font-weight: 700;
    color: #002200;
    font-family: 'Orbitron', monospace;
    font-size: 1.1rem;
    cursor: pointer;
    box-shadow: 0 0 20px #00ff99;
    transition: background-color 0.3s ease;
  }
  button:hover {
    background: #00cc77;
  }
</style>
</head>
<body>

<div class="jarvis-container" aria-label="Jarvis Circular Interface">
  <div class="ring"></div>
  <div class="ring-inner"></div>
  <div class="core">JARVIS</div>
</div>

<div class="display" id="display" aria-live="polite" aria-atomic="true" role="log">
  Welcome, Boss! How can I assist you today?
</div>

<div class="input-area">
  <input type="text" id="commandInput" placeholder="Type your command here..." aria-label="Command input"/>
  <button id="speakBtn" aria-label="Send command">Speak</button>
</div>

<script>
  const display = document.getElementById('display');
  const input = document.getElementById('commandInput');
  const speakBtn = document.getElementById('speakBtn');

  // Simulate response (You can replace this with fetch() to your Python backend)
  function jarvisRespond(text) {
    display.textContent = text;
  }

  speakBtn.addEventListener('click', () => {
    const command = input.value.trim();
    if (!command) return;

    // Show the user command first
    display.textContent = "You: " + command;

    // Simulated Jarvis response
    setTimeout(() => {
      jarvisRespond("Jarvis: I'm processing your command: \"" + command + "\"");
      input.value = "";
    }, 500);
  });

  // Optional: submit with Enter key
  input.addEventListener('keypress', e => {
    if (e.key === 'Enter') {
      speakBtn.click();
    }
  });
</script>

</body>
</html>

