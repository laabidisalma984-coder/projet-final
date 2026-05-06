import React, { useState, useEffect } from 'react';

function AppointmentList() {
  const [appointments, setAppointments] = useState([]);
  const [loading, setLoading] = useState(true);
  const [filter, setFilter] = useState('all');

  useEffect(() => {
    fetchAppointments();
  }, []);

  const fetchAppointments = async () => {
    try {
      let url = 'http://localhost:8000/api/appointments/';
      if (filter === 'upcoming') {
        url = 'http://localhost:8000/api/appointments/upcoming/';
      }
      
      const response = await fetch(url);
      const data = await response.json();
      setAppointments(data.results || data);
      setLoading(false);
    } catch (error) {
      console.error('Error fetching appointments:', error);
      setLoading(false);
    }
  };

  const handleStatusChange = async (appointmentId, newStatus) => {
    try {
      const url = `http://localhost:8000/api/appointments/${appointmentId}/${newStatus}/`;
      const response = await fetch(url, { method: 'POST' });
      if (response.ok) {
        fetchAppointments();
      }
    } catch (error) {
      console.error('Error updating appointment:', error);
    }
  };

  const getStatusBadgeClass = (status) => {
    const statusClasses = {
      'scheduled': 'badge-warning',
      'confirmed': 'badge-success',
      'cancelled': 'badge-danger',
      'completed': 'badge-info',
      'noshow': 'badge-secondary'
    };
    return statusClasses[status] || 'badge-light';
  };

  if (loading) return <div className="alert alert-info">Loading appointments...</div>;

  return (
    <div className="container mt-4">
      <h2>Appointments</h2>

      <div className="mb-3">
        <select 
          className="form-select" 
          value={filter} 
          onChange={(e) => {
            setFilter(e.target.value);
            fetchAppointments();
          }}
        >
          <option value="all">All Appointments</option>
          <option value="upcoming">Upcoming Only</option>
        </select>
      </div>

      {appointments.length === 0 ? (
        <div className="alert alert-warning">No appointments found</div>
      ) : (
        <div className="table-responsive">
          <table className="table table-striped table-hover">
            <thead>
              <tr>
                <th>Patient</th>
                <th>Practitioner</th>
                <th>Date & Time</th>
                <th>Reason</th>
                <th>Status</th>
                <th>Actions</th>
              </tr>
            </thead>
            <tbody>
              {appointments.map(appointment => (
                <tr key={appointment.id}>
                  <td>{appointment.patient_name}</td>
                  <td>{appointment.practitioner_name || 'N/A'}</td>
                  <td>{new Date(appointment.start_time).toLocaleString()}</td>
                  <td>{appointment.reason}</td>
                  <td>
                    <span className={`badge ${getStatusBadgeClass(appointment.status)}`}>
                      {appointment.status}
                    </span>
                  </td>
                  <td>
                    {appointment.status === 'scheduled' && (
                      <>
                        <button 
                          className="btn btn-sm btn-success me-2"
                          onClick={() => handleStatusChange(appointment.id, 'confirm')}
                        >
                          Confirm
                        </button>
                        <button 
                          className="btn btn-sm btn-danger"
                          onClick={() => handleStatusChange(appointment.id, 'cancel')}
                        >
                          Cancel
                        </button>
                      </>
                    )}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}

export default AppointmentList;
