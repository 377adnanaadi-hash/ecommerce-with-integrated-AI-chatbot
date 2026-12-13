import { useState } from 'react'
import './App.css'

function App() {
  const [message, setmessage] = useState("")
  async function Handlesend(){
    const response= await fetch(
      "http://127.0.0.1:8000/api/chat/",
      {
        method: "POST",
        headers:{
          "content-type": "application/json"
        },
        body:JSON.stringify({
          message:message
        })
      }

    )
    const data= await response.json()
    console.log(data.reply)
  }

  return (
    <div>
      <h1>tiktik Chatbot</h1>
      <p>How can I help you today?</p>

      <input
        type='text'
        placeholder='Ask Anything...'
        value={message}
        onChange={(event) => setmessage(event.target.value)}
      />

       <button onClick={Handlesend}>Send</button>
    </div>
  )
}
    
export default App
