import { useState } from 'react'
import './App.css'

function App() {

  const [message, setMessage] = useState("")
  const [messages, setMessages] = useState([])
  const [isOpen, setIsOpen] = useState(false)

  async function Handlesend() {

    if (!message.trim()) return

    setMessages(function(preMessages) {
      return [
        ...preMessages,
        { sender: "user", text: message }
      ]
    })

    const response = await fetch(
      "http://127.0.0.1:8001/api/chat/",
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

    setMessages(function(preMessages) {
      return [
        ...preMessages,
        { sender: "bot", text: data.reply }
      ]
    })

    setMessage("")
  }

  return (
    <div className="chatbot-container">

      {isOpen && (
        <div className="chat-window">

          <div className="chat-header">
            <h3>TikTik Chatbot</h3>
            <button onClick={() => setIsOpen(false)}>
              X
            </button>
          </div>

          <div className="chat-messages">
            <p>How can I help you today?</p>

            {messages.map((msg, index) => (
              <p key={index}>
                <strong>{msg.sender}:</strong> {msg.text}
              </p>
            ))}
          </div>

          <div className="chat-input">
            <input
              type="text"
              placeholder="Ask Anything..."
              value={message}
              onChange={(event) => setMessage(event.target.value)}
            />

            <button onClick={Handlesend}>Send</button>
          </div>

        </div>
      )}

      <button
        className="chat-toggle"
        onClick={() => setIsOpen(!isOpen)}
      >
        {isOpen ? "Close" : "Chat"}
      </button>

    </div>
  )
}

export default App