import React from 'react';

function ObservationList({ observations, onDeleteObservation }) {
  if (!observations || observations.length === 0) {
    return <div className="empty-message">No observations found.</div>;
  }

  return (
    <div className="observations-list">
      <table className="observations-table">
        <thead>
          <tr>
            <th>Patient</th>
            <th>Observation Type</th>
            <th>Value</th>
            <th>Unit</th>
            <th>Date</th>
            <th>Action</th>
          </tr>
        </thead>
        <tbody>
          {observations.map((obs) => (
            <tr key={obs.id}>
              <td>
                {obs.subject?.display || 
                 `${obs.patient_name || 'Unknown Patient'}`}
              </td>
              <td>
                {obs.code?.coding?.[0]?.display || 
                 obs.observation_type || 
                 'N/A'}
              </td>
              <td>{obs.valueQuantity?.value || obs.value || 'N/A'}</td>
              <td>{obs.valueQuantity?.unit || obs.unit || 'N/A'}</td>
              <td>
                {new Date(obs.effectiveDateTime || obs.effective_date).toLocaleDateString()}
              </td>
              <td>
                <button
                  className="btn btn-danger btn-sm"
                  onClick={() => onDeleteObservation(obs.id)}
                >
                  Delete
                </button>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

export default ObservationList;
