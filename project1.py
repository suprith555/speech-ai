"use client";

import { useRef, useState } from "react";

export default function Home() {
  const [recording, setRecording] = useState(false);
  const [audioURL, setAudioURL] = useState("");

  const mediaRecorderRef = useRef(null);
  const audioChunksRef = useRef([]);

  const startRecording = async () => {
    try {
      const stream = await navigator.mediaDevices.getUserMedia({
        audio: true,
      });

      const mediaRecorder = new MediaRecorder(stream);

      mediaRecorderRef.current = mediaRecorder;

      audioChunksRef.current = [];

      mediaRecorder.ondataavailable = (event) => {
        audioChunksRef.current.push(event.data);
      };

      mediaRecorder.onstop = () => {
        const audioBlob = new Blob(audioChunksRef.current, {
          type: "audio/webm",
        });

        const audioUrl = URL.createObjectURL(audioBlob);

        setAudioURL(audioUrl);
      };

      mediaRecorder.start();

      setRecording(true);
    } catch (error) {
      console.error("Microphone Error:", error);
      alert("Microphone access denied");
    }
  };

  const stopRecording = () => {
    mediaRecorderRef.current.stop();
    setRecording(false);
  };

  return (
    <main className="min-h-screen flex flex-col items-center justify-center bg-gray-100 p-5">
      <h1 className="text-4xl font-bold mb-10">
        Speech To Text Recorder
      </h1>

      {!recording ? (
        <button
          onClick={startRecording}
          className="bg-green-500 text-white px-6 py-3 rounded-xl text-xl"
        >
          Start Recording
        </button>
      ) : (
        <button
          onClick={stopRecording}
          className="bg-red-500 text-white px-6 py-3 rounded-xl text-xl"
        >
          Stop Recording
        </button>
      )}

      {audioURL && (
        <div className="mt-10 flex flex-col items-center">
          <audio controls src={audioURL}></audio>

          <a
            href={audioURL}
            download="recording.webm"
            className="mt-5 bg-blue-500 text-white px-4 py-2 rounded-lg"
          >
            Download Recording
          </a>
        </div>
      )}
    </main>
  );
}