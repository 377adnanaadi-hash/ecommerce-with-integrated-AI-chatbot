import { useState } from 'react'
import './App.css'

function App() {

  const [message, setMessage] = useState("")
  const [messages, setMessages] = useState([])

  async function Handlesend() {

    // Add user message
    setMessages(function(preMessages) {
      return [
        ...preMessages,
        { sender: "user", text: message }
      ]
    })

    const response = await fetch(
      "http://127.0.0.1:8000/api/chat/",
      {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({
          message: message
        })
      }
    )

    const data = await response.json()

    // Add Gemini reply
    setMessages(function(preMessages) {
      return [
        ...preMessages,
        { sender: "bot", text: data.reply }
      ]
    })

    setMessage("")
  }

  return (
    <div>
      <h1>tiktik Chatbot</h1>
      <p>How can I help you today?</p>

      <div>
        {messages.map((msg, index) => (
          <p key={index}>
            <strong>{msg.sender}:</strong> {msg.text}
          </p>
        ))}
      </div>

      <input
        type="text"
        placeholder="Ask Anything..."
        value={message}
        onChange={(event) => setMessage(event.target.value)}
      />

      <button onClick={Handlesend}>Send</button>
    </div>
  )
}

export default App