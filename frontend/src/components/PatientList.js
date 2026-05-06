import React from 'react';

function PatientList({ patients, onSelectPatient, onDeletePatient, selectedPatient }) {
  if (!patients || patients.length === 0) {
    return <div className="empty-message">No patients found. Add a new patient to get started.</div>;
  }

  return (
    <div className="patient-list">
      {patients.map((patient) => (
        <div
          key={patient.id}
          className={`patient-card ${selectedPatient?.id === patient.id ? 'selected' : ''}`}
          onClick={() => onSelectPatient(patient)}
        >
          <div className="patient-card-header">
            <h3>
              {patient.name?.[0]?.family || patient.family_name || 'Unknown'}{' '}
              {patient.name?.[0]?.given?.[0] || patient.given_name || ''}
            </h3>
            <button
              className="btn btn-danger btn-sm"
              onClick={(e) => {
                e.stopPropagation();
                onDeletePatient(patient.id);
              }}
            >
              Delete
            </button>
          </div>
          <div className="patient-card-info">
            <p>
              <strong>Gender:</strong> {patient.gender || 'N/A'}
            </p>
            <p>
              <strong>Birth Date:</strong> {patient.birthDate || patient.birth_date || 'N/A'}
            </p>
            <p>
              <strong>ID:</strong> {patient.identifier?.[0]?.value || patient.identifier || patient.id}
            </p>
          </div>
        </div>
      ))}
    </div>
  );
}

export default PatientList;
