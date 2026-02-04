let ws;
function start() {
  ws = new WebSocket("ws://localhost:8000/ws/audio");
  ws.onopen = () => {
    setInterval(sendAudio, 2000);
  };
  ws.onmessage = (event) => {
    const data = JSON.parse(event.data);
    document.getElementById("output").innerHTML = `
      <p><b>Transcript:</b> ${data.text}</p>
      <p><b>Risk Score:</b> ${data.risk_score}</p>
      <h2>Status: ${data.label}</h2>
    `;
  };
}
async function start() {
  ws = new WebSocket("ws://localhost:8000/ws/audio");

  ws.onopen = async () => {
    const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
    const audioContext = new AudioContext();
    const source = audioContext.createMediaStreamSource(stream);
    const processor = audioContext.createScriptProcessor(4096, 1, 1);

    source.connect(processor);
    processor.connect(audioContext.destination);

    processor.onaudioprocess = (e) => {
      const audioData = e.inputBuffer.getChannelData(0);
      const buffer = new Float32Array(audioData);
      ws.send(buffer);
    };
  };

  ws.onmessage = (event) => {
    const data = JSON.parse(event.data);
    document.getElementById("output").innerHTML = `
      <p>${data.text}</p>
      <h2>${data.label}</h2>
    `;
  };
}

