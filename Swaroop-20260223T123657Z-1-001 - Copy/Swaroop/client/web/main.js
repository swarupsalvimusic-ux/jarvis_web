const { Room } = LivekitClient;

const connectBtn = document.getElementById("connect");
const disconnectBtn = document.getElementById("disconnect");
const statusText = document.getElementById("status");

let room;

async function fetchToken() {
  const res = await fetch("http://localhost:3001/token");
  if (!res.ok) {
    throw new Error("Failed to fetch token");
  }
  const data = await res.json();
  return data.token;
}

async function connect() {
  statusText.innerText = "Connecting...";
  connectBtn.disabled = true;

  const token = await fetchToken();

  room = new Room();

  room.on("trackSubscribed", (track, publication, participant) => {
    if (track.kind === "audio") {
      const audioElement = track.attach();
      document.body.appendChild(audioElement);
      audioElement.play();
    }
  });

  await room.connect("wss://robo-nlzfaudw.livekit.cloud", token);

  await room.localParticipant.setMicrophoneEnabled(true);

  statusText.innerText = "🎧 Listening...";
  disconnectBtn.disabled = false;

  console.log("Connected to room:", room.name);
}

async function disconnect() {
  if (room) {
    document.querySelectorAll("audio").forEach(el => el.remove());
    room.disconnect();
    room = null;
  }

  statusText.innerText = "Idle";
  connectBtn.disabled = false;
  disconnectBtn.disabled = true;
}

connectBtn.onclick = connect;
disconnectBtn.onclick = disconnect;