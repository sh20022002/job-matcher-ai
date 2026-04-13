import React, { useState } from 'react';
import axios from 'axios';

const JobProcessor = ({ resumeId }) => {
  const [jobLink, setJobLink] = useState('');
  const [processing, setProcessing] = useState(false);
  const [result, setResult] = useState(null);

  const handleProcess = async () => {
    if (!jobLink || !resumeId) {
      alert('Please upload resume and provide job link');
      return;
    }

    setProcessing(true);
    try {
      const response = await axios.post('http://localhost:8000/api/process-job', {
        job_link: jobLink,
        resume_id: resumeId
      });
      setResult(response.data);
    } catch (error) {
      console.error('Processing error:', error);
      alert('Error processing job');
    } finally {
      setProcessing(false);
    }
  };

  return (
    <div className="card">
      <h2>Process Job</h2>
      <div className="form-group">
        <label>Job Link:</label>
        <input
          type="url"
          value={jobLink}
          onChange={(e) => setJobLink(e.target.value)}
          placeholder="https://..."
        />
      </div>
      
      <button 
        onClick={handleProcess} 
        disabled={!jobLink || !resumeId || processing}
      >
        {processing ? 'Processing...' : 'Process & Tailor Resume'}
      </button>

      {result && (
        <div className="result">
          <h3>Match Score: {result.match_score}%</h3>
          <p><strong>Matched Skills:</strong> {result.matched_skills.join(', ')}</p>
          
          <div className="section">
            <h4>Resume Changes:</h4>
            <pre>{JSON.stringify(result.tailored_resume.changes_made, null, 2)}</pre>
          </div>

          <div className="section">
            <h4>Generated Cover Letter:</h4>
            <p>{result.cover_letter.cover_letter}</p>
            <p><strong>Key Points:</strong> {result.cover_letter.key_points.join(', ')}</p>
          </div>

          <div className="section">
            <h4>Relevant GitHub Projects:</h4>
            {result.github_projects.map((project, idx) => (
              <div key={idx} className="project">
                <h5>
                  <a href={project.url} target="_blank" rel="noopener noreferrer">
                    {project.repo_name}
                  </a>
                </h5>
                <p>{project.description}</p>
                <strong>Learnings:</strong>
                <ul>
                  {project.learnings.map((l, i) => <li key={i}>{l}</li>)}
                </ul>
                <strong>Problems Solved:</strong>
                <ul>
                  {project.problems_solved.map((p, i) => <li key={i}>{p}</li>)}
                </ul>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
};

export default JobProcessor;
