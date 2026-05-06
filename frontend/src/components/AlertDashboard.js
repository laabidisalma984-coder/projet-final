import React, { useState, useEffect, useCallback } from 'react';

function AlertDashboard() {
  const [alerts, setAlerts] = useState([]);
  const [loading, setLoading] = useState(true);
  const [severityFilter, setSeverityFilter] = useState('');

  const fetchAlerts = useCallback(async () => {
    try {
      let url = 'http://localhost:8000/api/alerts/';
      if (severityFilter) {
        url += `?severity=${severityFilter}`;
      }
      
      const response = await fetch(url);
      const data = await response.json();
      setAlerts(data.results || data);
      setLoading(false);
    } catch (error) {
      console.error('Error fetching alerts:', error);
      setLoading(false);
    }
  }, [severityFilter]);

  useEffect(() => {
    fetchAlerts();
    const interval = setInterval(fetchAlerts, 30000); // Refresh every 30 seconds
    return () => clearInterval(interval);
  }, [fetchAlerts]);

  const resolveAlert = async (alertId) => {
    try {
      const response = await fetch(`http://localhost:8000/api/alerts/${alertId}/resolve/`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' }
      });
      
      if (response.ok) {
        fetchAlerts();
      }
    } catch (error) {
      console.error('Error resolving alert:', error);
    }
  };

  const getSeverityColor = (severity) => {
    const colors = {
      'critical': 'danger',
      'warning': 'warning',
      'info': 'info'
    };
    return colors[severity] || 'secondary';
  };

  const getSeverityIcon = (severity) => {
    const icons = {
      'critical': '⚠️',
      'warning': '⚡',
      'info': 'ℹ️'
    };
    return icons[severity] || '📌';
  };

  const unresolved = alerts.filter(a => !a.is_resolved);
  const resolved = alerts.filter(a => a.is_resolved);

  if (loading) return <div className="alert alert-info">Loading alerts...</div>;

  return (
    <div className="container mt-4">
      <h2>System Alerts</h2>

        <div className="row mb-4">
        <div className="col-md-3">
          <div className="alert alert-danger text-center">
            <h4>{alerts.filter(a => a.severity === 'critical' && !a.is_resolved).length}</h4>
            <p>Critical Alerts</p>
          </div>
        </div>
        <div className="col-md-3">
          <div className="alert alert-warning text-center">
            <h4>{alerts.filter(a => a.severity === 'warning' && !a.is_resolved).length}</h4>
            <p>Warnings</p>
          </div>
        </div>
        <div className="col-md-3">
          <div className="alert alert-info text-center">
            <h4>{alerts.filter(a => a.severity === 'info' && !a.is_resolved).length}</h4>
            <p>Info</p>
          </div>
        </div>
        <div className="col-md-3">
          <div className="alert alert-secondary text-center">
            <h4>{alerts.filter(a => a.is_resolved).length}</h4>
            <p>Resolved</p>
          </div>
        </div>
      </div>

      <div className="mb-3">
        <select 
          className="form-select" 
          value={severityFilter} 
          onChange={(e) => setSeverityFilter(e.target.value)}
        >
          <option value="">All Severities</option>
          <option value="critical">Critical</option>
          <option value="warning">Warning</option>
          <option value="info">Info</option>
        </select>
      </div>

      <h3>Unresolved Alerts ({unresolved.length})</h3>
      {unresolved.length === 0 ? (
        <div className="alert alert-success">✅ No unresolved alerts</div>
      ) : (
        <div className="list-group mb-4">
          {unresolved.map(alert => (
            <div key={alert.id} className={`list-group-item list-group-item-${getSeverityColor(alert.severity)}`}>
              <div className="d-flex justify-content-between align-items-start">
                <div className="flex-grow-1">
                  <h5 className="mb-1">
                    {getSeverityIcon(alert.severity)} {alert.title}
                  </h5>
                  <p className="mb-1">{alert.message}</p>
                  <small>
                    <strong>Patient:</strong> {alert.patient_name}<br />
                    {alert.observation_details && (
                      <>
                        <strong>Observation:</strong> {alert.observation_details.type} ({alert.observation_details.value} {alert.observation_details.unit})<br />
                      </>
                    )}
                    <strong>Created:</strong> {new Date(alert.created_at).toLocaleString()}
                  </small>
                </div>
                <button 
                  className="btn btn-sm btn-primary ms-2"
                  onClick={() => resolveAlert(alert.id)}
                >
                  Resolve
                </button>
              </div>
            </div>
          ))}
        </div>
      )}

      {resolved.length > 0 && (
        <>
          <h3>Resolved Alerts ({resolved.length})</h3>
          <div className="list-group">
            {resolved.slice(0, 5).map(alert => (
              <div key={alert.id} className="list-group-item list-group-item-light">
                <small>✓ {alert.title} - {alert.patient_name}</small>
              </div>
            ))}
          </div>
        </>
      )}
    </div>
  );
}

export default AlertDashboard;
