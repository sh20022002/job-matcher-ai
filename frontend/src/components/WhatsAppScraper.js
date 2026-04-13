import React, { useState } from 'react';
import axios from 'axios';

const WhatsAppScraper = ({ onJobsFound }) => {
  const [scraping, setScraping] = useState(false);
  const [jobs, setJobs] = useState([]);

  const handleScrape = async () => {
    setScraping(true);
    try {
      const response = await axios.post('http://localhost:8000/api/scrape-whatsapp');
      setJobs(response.data.jobs);
      if (onJobsFound) {
        onJobsFound(response.data.jobs);
      }
    } catch (error) {
      console.error('Scraping error:', error);
      alert('Make sure WhatsApp Web is logged in and the chat names match your settings');
    } finally {
      setScraping(false);
    }
  };

  return (
    <div className="card">
      <h2>Scan WhatsApp Chats</h2>
      <p>Scans 2 WhatsApp chats for job links</p>
      <button 
        onClick={handleScrape} 
        disabled={scraping}
      >
        {scraping ? 'Scanning...' : 'Start WhatsApp Scan'}
      </button>
      
      {jobs.length > 0 && (
        <div className="jobs-found">
          <h3>Found {jobs.length} Job Links</h3>
          <ul>
            {jobs.map((job, idx) => (
              <li key={idx}>
                <a href={job.link} target="_blank" rel="noopener noreferrer">
                  {job.link}
                </a>
                <small>From: {job.source_chat}</small>
              </li>
            ))}
          </ul>
        </div>
      )}
    </div>
  );
};

export default WhatsAppScraper;
