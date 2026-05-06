import React, { useState, useEffect } from 'react';

function Analytics() {
  const [stats, setStats] = useState({
    totalPatients: 0,
    totalAppointments: 0,
    totalMedications: 0,
    activeAlerts: 0,
    practitioners: 0,
    appointmentsByStatus: {},
    recentAppointments: [],
    activePatients: []
  });
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchAnalytics();
  }, []);

  const fetchAnalytics = async () => {
    try {
      const [patients, appointments, medications, alerts, practitioners] = await Promise.all([
        fetch('http://localhost:8000/api/patients/').then(r => r.json()),
        fetch('http://localhost:8000/api/appointments/').then(r => r.json()),
        fetch('http://localhost:8000/api/medications/').then(r => r.json()),
        fetch('http://localhost:8000/api/alerts/').then(r => r.json()),
        fetch('http://localhost:8000/api/practitioners/').then(r => r.json())
      ]);

      const appointmentsData = appointments.results || appointments;
      const alertsData = alerts.results || alerts;

      // Count appointments by status
      const statusCount = {};
      appointmentsData.forEach(apt => {
        statusCount[apt.status] = (statusCount[apt.status] || 0) + 1;
      });

      setStats({
        totalPatients: (patients.results || patients).length,
        totalAppointments: appointmentsData.length,
        totalMedications: (medications.results || medications).length,
        activeAlerts: alertsData.filter(a => !a.is_resolved).length,
        practitioners: (practitioners.results || practitioners).length,
        appointmentsByStatus: statusCount,
        recentAppointments: appointmentsData.slice(0, 5),
        activePatients: (patients.results || patients).slice(0, 5)
      });

      setLoading(false);
    } catch (error) {
      console.error('Error fetching analytics:', error);
      setLoading(false);
    }
  };

  if (loading) return <div className="alert alert-info">Loading analytics...</div>;

  return (
    <div className="container mt-4">
      <h2>System Analytics & Dashboard</h2>

      {/* Key Statistics */}
      <div className="row mb-4">
        <div className="col-md-6 col-lg-3 mb-3">
          <div className="card bg-primary text-white">
            <div className="card-body">
              <h3>{stats.totalPatients}</h3>
              <p className="card-text">Total Patients</p>
            </div>
          </div>
        </div>
        
        <div className="col-md-6 col-lg-3 mb-3">
          <div className="card bg-success text-white">
            <div className="card-body">
              <h3>{stats.practitioners}</h3>
              <p className="card-text">Practitioners</p>
            </div>
          </div>
        </div>
        
        <div className="col-md-6 col-lg-3 mb-3">
          <div className="card bg-info text-white">
            <div className="card-body">
              <h3>{stats.totalAppointments}</h3>
              <p className="card-text">Total Appointments</p>
            </div>
          </div>
        </div>
        
        <div className="col-md-6 col-lg-3 mb-3">
          <div className="card bg-warning text-white">
            <div className="card-body">
              <h3>{stats.totalMedications}</h3>
              <p className="card-text">Active Medications</p>
            </div>
          </div>
        </div>
      </div>

      {/* Alerts Status */}
      <div className="row mb-4">
        <div className="col-md-12">
          <div className="card bg-danger text-white">
            <div className="card-body">
              <h4>⚠️ Active Alerts: {stats.activeAlerts}</h4>
              <p>Unresolved system and patient alerts requiring attention</p>
            </div>
          </div>
        </div>
      </div>

      {/* Appointments by Status */}
      <div className="row mb-4">
        <div className="col-md-6">
          <div className="card">
            <div className="card-header">
              <h5>Appointments by Status</h5>
            </div>
            <div className="card-body">
              {Object.entries(stats.appointmentsByStatus).length === 0 ? (
                <p>No appointments scheduled</p>
              ) : (
                <ul className="list-group list-group-flush">
                  {Object.entries(stats.appointmentsByStatus).map(([status, count]) => (
                    <li key={status} className="list-group-item d-flex justify-content-between align-items-center">
                      <span className="text-capitalize">{status}</span>
                      <span className="badge bg-primary rounded-pill">{count}</span>
                    </li>
                  ))}
                </ul>
              )}
            </div>
          </div>
        </div>

        {/* Recent Activity */}
        <div className="col-md-6">
          <div className="card">
            <div className="card-header">
              <h5>Recent Appointments</h5>
            </div>
            <div className="card-body">
              {stats.recentAppointments.length === 0 ? (
                <p>No recent appointments</p>
              ) : (
                <ul className="list-group list-group-flush">
                  {stats.recentAppointments.map(apt => (
                    <li key={apt.id} className="list-group-item">
                      <small>
                        <strong>{apt.patient_name}</strong><br />
                        {new Date(apt.start_time).toLocaleString()}<br />
                        <span className={`badge bg-${apt.status === 'confirmed' ? 'success' : 'warning'}`}>
                          {apt.status}
                        </span>
                      </small>
                    </li>
                  ))}
                </ul>
              )}
            </div>
          </div>
        </div>
      </div>

      {/* Patient Summary */}
      <div className="row">
        <div className="col-md-12">
          <div className="card">
            <div className="card-header">
              <h5>Active Patients</h5>
            </div>
            <div className="card-body">
              {stats.activePatients.length === 0 ? (
                <p>No patients found</p>
              ) : (
                <div className="table-responsive">
                  <table className="table table-sm">
                    <thead>
                      <tr>
                        <th>Name</th>
                        <th>Gender</th>
                        <th>Birth Date</th>
                        <th>Registered</th>
                      </tr>
                    </thead>
                    <tbody>
                      {stats.activePatients.map(patient => (
                        <tr key={patient.id}>
                          <td>{patient.family_name} {patient.given_name}</td>
                          <td className="text-capitalize">{patient.gender}</td>
                          <td>{new Date(patient.birth_date).toLocaleDateString()}</td>
                          <td>{new Date(patient.created_at).toLocaleDateString()}</td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              )}
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}

export default Analytics;
