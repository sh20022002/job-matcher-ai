import React, { useState } from 'react';
import {
  ResumeUpload,
  WhatsAppScraper,
  JobProcessor,
  ChatAgent,
  JobsList
} from './components';
import './App.css';

function App() {
  const [resumeId, setResumeId] = useState(null);
  const [activeTab, setActiveTab] = useState('home');

  return (
    <div className="App">
      <header className="header">
        <h1>🤖 Job Matcher AI</h1>
        <p>Tailored resumes and cover letters with Claude</p>
      </header>

      <nav className="nav">
        <button
          className={activeTab === 'home' ? 'active' : ''}
          onClick={() => setActiveTab('home')}
        >
          Home
        </button>
        <button
          className={activeTab === 'chat' ? 'active' : ''}
          onClick={() => setActiveTab('chat')}
        >
          Chat Agent
        </button>
        <button
          className={activeTab === 'jobs' ? 'active' : ''}
          onClick={() => setActiveTab('jobs')}
        >
          My Jobs
        </button>
      </nav>

      <main className="main-content">
        {activeTab === 'home' && (
          <>
            <ResumeUpload onUploadSuccess={setResumeId} />
            {resumeId && (
              <>
                <WhatsAppScraper />
                <JobProcessor resumeId={resumeId} />
              </>
            )}
          </>
        )}

        {activeTab === 'chat' && (
          <ChatAgent />
        )}

        {activeTab === 'jobs' && (
          <JobsList />
        )}
      </main>

      <footer className="footer">
        <p>Built with Claude AI • MongoDB • React</p>
      </footer>
    </div>
  );
}

export default App;
