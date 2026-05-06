import React, { useState } from 'react';

function PatientForm({ onSubmit, onCancel }) {
  const [formData, setFormData] = useState({
    family_name: '',
    given_name: '',
    gender: 'male',
    birth_date: '',
    phone: '',
    email: '',
    address: '',
  });

  const [errors, setErrors] = useState({});

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData(prev => ({
      ...prev,
      [name]: value
    }));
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
    if (!formData.family_name.trim()) newErrors.family_name = 'Family name is required';
    if (!formData.given_name.trim()) newErrors.given_name = 'Given name is required';
    if (!formData.birth_date) newErrors.birth_date = 'Birth date is required';

    if (Object.keys(newErrors).length > 0) {
      setErrors(newErrors);
      return;
    }

    onSubmit(formData);
    setFormData({
      family_name: '',
      given_name: '',
      gender: 'male',
      birth_date: '',
      phone: '',
      email: '',
      address: '',
    });
  };

  return (
    <form className="form-container" onSubmit={handleSubmit}>
      <div className="form-group">
        <label htmlFor="family_name">Family Name *</label>
        <input
          type="text"
          id="family_name"
          name="family_name"
          value={formData.family_name}
          onChange={handleChange}
          className={errors.family_name ? 'error' : ''}
        />
        {errors.family_name && <span className="error-text">{errors.family_name}</span>}
      </div>

      <div className="form-group">
        <label htmlFor="given_name">Given Name *</label>
        <input
          type="text"
          id="given_name"
          name="given_name"
          value={formData.given_name}
          onChange={handleChange}
          className={errors.given_name ? 'error' : ''}
        />
        {errors.given_name && <span className="error-text">{errors.given_name}</span>}
      </div>

      <div className="form-group">
        <label htmlFor="gender">Gender</label>
        <select
          id="gender"
          name="gender"
          value={formData.gender}
          onChange={handleChange}
        >
          <option value="male">Male</option>
          <option value="female">Female</option>
          <option value="other">Other</option>
          <option value="unknown">Unknown</option>
        </select>
      </div>

      <div className="form-group">
        <label htmlFor="birth_date">Birth Date *</label>
        <input
          type="date"
          id="birth_date"
          name="birth_date"
          value={formData.birth_date}
          onChange={handleChange}
          className={errors.birth_date ? 'error' : ''}
        />
        {errors.birth_date && <span className="error-text">{errors.birth_date}</span>}
      </div>

      <div className="form-group">
        <label htmlFor="phone">Phone Number</label>
        <input
          type="tel"
          id="phone"
          name="phone"
          value={formData.phone}
          onChange={handleChange}
          placeholder="e.g., +1-555-123-4567"
        />
      </div>

      <div className="form-group">
        <label htmlFor="email">Email</label>
        <input
          type="email"
          id="email"
          name="email"
          value={formData.email}
          onChange={handleChange}
          placeholder="e.g., patient@example.com"
        />
      </div>

      <div className="form-group">
        <label htmlFor="address">Address</label>
        <input
          type="text"
          id="address"
          name="address"
          value={formData.address}
          onChange={handleChange}
          placeholder="e.g., 123 Main St, City, Country"
        />
      </div>

      <div className="form-actions">
        <button type="submit" className="btn btn-primary">
          Create Patient
        </button>
        <button type="button" className="btn btn-secondary" onClick={onCancel}>
          Cancel
        </button>
      </div>
    </form>
  );
}

export default PatientForm;
