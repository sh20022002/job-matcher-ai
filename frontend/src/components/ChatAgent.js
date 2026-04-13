import React, { useState, useRef, useEffect } from 'react';

const ChatAgent = () => {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState('');
  const [connected, setConnected] = useState(false);
  const wsRef = useRef(null);

  useEffect(() => {
    // Connect to WebSocket
    wsRef.current = new WebSocket('ws://localhost:8000/api/chat');
    
    wsRef.current.onopen = () => {
      setConnected(true);
      console.log('Connected to chat agent');
    };

    wsRef.current.onmessage = (event) => {
      const data = JSON.parse(event.data);
      setMessages(prev => [...prev, {
        role: data.role,
        content: data.content
      }]);
    };

    wsRef.current.onerror = (error) => {
      console.error('WebSocket error:', error);
      setConnected(false);
    };

    return () => {
      wsRef.current?.close();
    };
  }, []);

  const handleSendMessage = () => {
    if (!input.trim() || !connected) return;

    // Add user message
    setMessages(prev => [...prev, { role: 'user', content: input }]);

    // Send to server
    wsRef.current.send(JSON.stringify({ message: input }));
    setInput('');
  };

  return (
    <div className="card chat-container">
      <h2>Job Matching Assistant</h2>
      <p>Chat with Claude AI about your job search</p>
      
      <div className="chat-messages">
        {messages.map((msg, idx) => (
          <div key={idx} className={`message ${msg.role}`}>
            <strong>{msg.role === 'user' ? 'You' : 'Assistant'}:</strong>
            <p>{msg.content}</p>
          </div>
        ))}
      </div>

      <div className="chat-input">
        <input
          type="text"
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyPress={(e) => e.key === 'Enter' && handleSendMessage()}
          placeholder="Ask about jobs, resumes, skills..."
          disabled={!connected}
        />
        <button onClick={handleSendMessage} disabled={!connected}>
          Send
        </button>
      </div>
      
      <small>{connected ? '✓ Connected' : '✗ Disconnected'}</small>
    </div>
  );
};

export default ChatAgent;
