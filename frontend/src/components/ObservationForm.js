import React, { useState } from 'react';

function ObservationForm({ patients, selectedPatient, onSubmit, onCancel }) {
  const [formData, setFormData] = useState({
    patient_id: selectedPatient?.id || '',
    observation_type: 'heart-rate',
    value: '',
    unit: 'bpm',
    effective_date: new Date().toISOString().slice(0, 16),
  });

  const [errors, setErrors] = useState({});

  const observationTypes = [
    { value: 'blood-pressure', label: 'Blood Pressure', unit: 'mmHg' },
    { value: 'heart-rate', label: 'Heart Rate', unit: 'bpm' },
    { value: 'temperature', label: 'Temperature', unit: '°C' },
    { value: 'weight', label: 'Weight', unit: 'kg' },
    { value: 'height', label: 'Height', unit: 'cm' },
  ];

  const handleChange = (e) => {
    const { name, value } = e.target;
    
    if (name === 'observation_type') {
      const obsType = observationTypes.find(o => o.value === value);
      setFormData(prev => ({
        ...prev,
        [name]: value,
        unit: obsType?.unit || 'unit'
      }));
    } else {
      setFormData(prev => ({
        ...prev,
        [name]: value
      }));
    }

    if (errors[name]) {
      setErrors(prev => ({
        ...prev,
        [name]: ''
      }));
    }
  };

  const handleSubmit = (e) => {
    e.preventDefault();

    // Validation
    const newErrors = {};
    if (!formData.patient_id) newErrors.patient_id = 'Patient is required';
    if (!formData.value) newErrors.value = 'Value is required';
    if (isNaN(parseFloat(formData.value))) newErrors.value = 'Value must be a number';
    if (!formData.effective_date) newErrors.effective_date = 'Date is required';

    if (Object.keys(newErrors).length > 0) {
      setErrors(newErrors);
      return;
    }

    onSubmit({
      ...formData,
      effective_date: new Date(formData.effective_date).toISOString()
    });

    setFormData({
      patient_id: selectedPatient?.id || '',
      observation_type: 'heart-rate',
      value: '',
      unit: 'bpm',
      effective_date: new Date().toISOString().slice(0, 16),
    });
  };

  return (
    <form className="form-container" onSubmit={handleSubmit}>
      <div className="form-group">
        <label htmlFor="patient_id">Patient *</label>
        <select
          id="patient_id"
          name="patient_id"
          value={formData.patient_id}
          onChange={handleChange}
          className={errors.patient_id ? 'error' : ''}
          disabled={!!selectedPatient}
        >
          <option value="">Select a patient</option>
          {patients.map((patient) => (
            <option key={patient.id} value={patient.id}>
              {patient.family_name || patient.name?.[0]?.family} {patient.given_name || patient.name?.[0]?.given?.[0]}
            </option>
          ))}
        </select>
        {errors.patient_id && <span className="error-text">{errors.patient_id}</span>}
      </div>

      <div className="form-group">
        <label htmlFor="observation_type">Observation Type</label>
        <select
          id="observation_type"
          name="observation_type"
          value={formData.observation_type}
          onChange={handleChange}
        >
          {observationTypes.map((type) => (
            <option key={type.value} value={type.value}>
              {type.label}
            </option>
          ))}
        </select>
      </div>

      <div className="form-group">
        <label htmlFor="value">Value *</label>
        <input
          type="number"
          id="value"
          name="value"
          step="0.01"
          value={formData.value}
          onChange={handleChange}
          placeholder="Enter value"
          className={errors.value ? 'error' : ''}
        />
        {errors.value && <span className="error-text">{errors.value}</span>}
      </div>

      <div className="form-group">
        <label htmlFor="unit">Unit</label>
        <input
          type="text"
          id="unit"
          name="unit"
          value={formData.unit}
          onChange={handleChange}
          readOnly
        />
      </div>

      <div className="form-group">
        <label htmlFor="effective_date">Date & Time *</label>
        <input
          type="datetime-local"
          id="effective_date"
          name="effective_date"
          value={formData.effective_date}
          onChange={handleChange}
          className={errors.effective_date ? 'error' : ''}
        />
        {errors.effective_date && <span className="error-text">{errors.effective_date}</span>}
      </div>

      <div className="form-actions">
        <button type="submit" className="btn btn-primary">
          Create Observation
        </button>
        <button type="button" className="btn btn-secondary" onClick={onCancel}>
          Cancel
        </button>
      </div>
    </form>
  );
}

export default ObservationForm;
