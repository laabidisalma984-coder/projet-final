import React, { useState, useEffect } from 'react';

function MedicationList() {
  const [medications, setMedications] = useState([]);
  const [loading, setLoading] = useState(true);
  const [filterPatient, setFilterPatient] = useState('');
  const [patients, setPatients] = useState([]);

  useEffect(() => {
    fetchPatients();
    fetchMedications();
  }, []);

  const fetchPatients = async () => {
    try {
      const response = await fetch('http://localhost:8000/api/patients/');
      const data = await response.json();
      setPatients(data.results || data);
    } catch (error) {
      console.error('Error fetching patients:', error);
    }
  };

  const fetchMedications = async () => {
    try {
      let url = 'http://localhost:8000/api/medications/';
      if (filterPatient) {
        url += `?patient=${filterPatient}`;
      }
      
      const response = await fetch(url);
      const data = await response.json();
      setMedications(data.results || data);
      setLoading(false);
    } catch (error) {
      console.error('Error fetching medications:', error);
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchMedications();
  }, [filterPatient]);

  if (loading) return <div className="alert alert-info">Loading medications...</div>;

  return (
    <div className="container mt-4">
      <h2>Medications</h2>

      <div className="mb-3">
        <select 
          className="form-select" 
          value={filterPatient} 
          onChange={(e) => setFilterPatient(e.target.value)}
        >
          <option value="">All Patients</option>
          {patients.map(patient => (
            <option key={patient.id} value={patient.id}>
              {patient.family_name} {patient.given_name}
            </option>
          ))}
        </select>
      </div>

      {medications.length === 0 ? (
        <div className="alert alert-warning">No medications found</div>
      ) : (
        <div className="table-responsive">
          <table className="table table-striped">
            <thead>
              <tr>
                <th>Patient</th>
                <th>Medication</th>
                <th>Dosage</th>
                <th>Frequency</th>
                <th>Route</th>
                <th>Start Date</th>
                <th>End Date</th>
                <th>Status</th>
              </tr>
            </thead>
            <tbody>
              {medications.map(medication => (
                <tr key={medication.id}>
                  <td>{medication.patient_name}</td>
                  <td>{medication.medication_name}</td>
                  <td>{medication.dosage} {medication.dosage_unit}</td>
                  <td>{medication.frequency.replace(/_/g, ' ')}</td>
                  <td>{medication.route}</td>
                  <td>{new Date(medication.start_date).toLocaleDateString()}</td>
                  <td>{medication.end_date ? new Date(medication.end_date).toLocaleDateString() : 'Ongoing'}</td>
                  <td>
                    <span className={`badge ${medication.active ? 'bg-success' : 'bg-secondary'}`}>
                      {medication.active ? 'Active' : 'Inactive'}
                    </span>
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

export default MedicationList;
