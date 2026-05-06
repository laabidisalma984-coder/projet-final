import React, { useState, useEffect } from 'react';

function PractitionerList() {
  const [practitioners, setPractitioners] = useState([]);
  const [loading, setLoading] = useState(true);
  const [filter, setFilter] = useState('');

  useEffect(() => {
    fetchPractitioners();
  }, []);

  const fetchPractitioners = async () => {
    try {
      const response = await fetch('http://localhost:8000/api/practitioners/');
      const data = await response.json();
      setPractitioners(data.results || data);
      setLoading(false);
    } catch (error) {
      console.error('Error fetching practitioners:', error);
      setLoading(false);
    }
  };

  const filteredPractitioners = practitioners.filter(p =>
    `${p.family_name} ${p.given_name}`.toLowerCase().includes(filter.toLowerCase()) ||
    (p.specialty && p.specialty.toLowerCase().includes(filter.toLowerCase()))
  );

  if (loading) return <div className="alert alert-info">Loading practitioners...</div>;

  return (
    <div className="container mt-4">
      <h2>Healthcare Practitioners</h2>
      
      <div className="mb-3">
        <input
          type="text"
          className="form-control"
          placeholder="Search by name or specialty..."
          value={filter}
          onChange={(e) => setFilter(e.target.value)}
        />
      </div>

      {filteredPractitioners.length === 0 ? (
        <div className="alert alert-warning">No practitioners found</div>
      ) : (
        <div className="row">
          {filteredPractitioners.map(practitioner => (
            <div key={practitioner.id} className="col-md-6 mb-3">
              <div className="card">
                <div className="card-body">
                  <h5 className="card-title">
                    Dr. {practitioner.family_name} {practitioner.given_name}
                  </h5>
                  <p className="card-text">
                  <strong>Qualification:</strong> {typeof practitioner.qualification === 'object' ? practitioner.qualification.display : practitioner.qualification}<br />
                    <strong>Specialty:</strong> {practitioner.specialty || 'N/A'}<br />
                    <strong>License:</strong> {practitioner.license_number}<br />
                    <strong>Email:</strong> {practitioner.email}<br />
                    <strong>Phone:</strong> {practitioner.phone}
                  </p>
                  <button className="btn btn-primary btn-sm">Schedule Appointment</button>
                </div>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}

export default PractitionerList;
