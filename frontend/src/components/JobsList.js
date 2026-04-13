import React, { useState, useEffect } from 'react';
import axios from 'axios';

const JobsList = () => {
  const [jobs, setJobs] = useState([]);
  const [filter, setFilter] = useState('all');
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    fetchJobs();
  }, [filter]);

  const fetchJobs = async () => {
    setLoading(true);
    try {
      const params = filter === 'all' ? {} : { status: filter };
      const response = await axios.get('http://localhost:8000/api/jobs', { params });
      setJobs(response.data.jobs);
    } catch (error) {
      console.error('Error fetching jobs:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleStatusUpdate = async (jobId, newStatus) => {
    try {
      await axios.put(`http://localhost:8000/api/jobs/${jobId}`, {
        status: newStatus
      });
      fetchJobs();
    } catch (error) {
      console.error('Error updating job:', error);
    }
  };

  return (
    <div className="card">
      <h2>Job Applications Tracker</h2>
      
      <div className="filter-buttons">
        <button 
          className={filter === 'all' ? 'active' : ''}
          onClick={() => setFilter('all')}
        >
          All
        </button>
        <button 
          className={filter === 'pending' ? 'active' : ''}
          onClick={() => setFilter('pending')}
        >
          Pending
        </button>
        <button 
          className={filter === 'matched' ? 'active' : ''}
          onClick={() => setFilter('matched')}
        >
          Matched
        </button>
        <button 
          className={filter === 'applied' ? 'active' : ''}
          onClick={() => setFilter('applied')}
        >
          Applied
        </button>
      </div>

      {loading ? (
        <p>Loading...</p>
      ) : (
        <div className="jobs-table">
          {jobs.map(job => (
            <div key={job.id} className="job-card">
              <h4>{job.job_title} - {job.company}</h4>
              <p>{job.description}</p>
              <p><strong>Match Score:</strong> {job.match_score}%</p>
              <p><strong>Status:</strong> {job.status}</p>
              
              <div className="action-buttons">
                <select 
                  value={job.status}
                  onChange={(e) => handleStatusUpdate(job.id, e.target.value)}
                >
                  <option value="pending">Pending</option>
                  <option value="matched">Matched</option>
                  <option value="applied">Applied</option>
                  <option value="rejected">Rejected</option>
                </select>
                
                {job.application_link && (
                  <a href={job.application_link} target="_blank" rel="noopener noreferrer">
                    Apply
                  </a>
                )}
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
};

export default JobsList;
