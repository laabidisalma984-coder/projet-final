import React, { useState, useEffect } from 'react';
import axios from 'axios';
import { 
  FiUsers, FiActivity, FiCalendar, FiPieChart, 
  FiAlertCircle, FiPlus, FiSearch, FiTrash2, 
  FiClock, FiHeart, FiSettings, FiUser
} from 'react-icons/fi';
import { FaUserMd, FaPills } from 'react-icons/fa';
import PatientList from './components/PatientList';
import PatientForm from './components/PatientForm';
import ObservationList from './components/ObservationList';
import ObservationForm from './components/ObservationForm';
import PractitionerList from './components/PractitionerList';
import AppointmentList from './components/AppointmentList';
import MedicationList from './components/MedicationList';
import AlertDashboard from './components/AlertDashboard';
import Analytics from './components/Analytics';
import './App.css';

function App() {
  const [patients, setPatients] = useState([]);
  const [observations, setObservations] = useState([]);
  const [selectedPatient, setSelectedPatient] = useState(null);
  const [showPatientForm, setShowPatientForm] = useState(false);
  const [showObservationForm, setShowObservationForm] = useState(false);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [searchTerm, setSearchTerm] = useState('');
  const [activeTab, setActiveTab] = useState('patients');

  const API_BASE_URL = 'http://localhost:8000/api';

  const fetchPatients = async () => {
    setLoading(true);
    try {
      const response = await axios.get(`${API_BASE_URL}/patients/`, {
        params: searchTerm ? { family_name: searchTerm } : {}
      });
      setPatients(response.data.results || response.data);
      setError(null);
    } catch (err) {
      setError('Failed to fetch patients. Please ensure the backend is running.');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  const fetchObservations = async (patientId = null) => {
    setLoading(true);
    try {
      let url = `${API_BASE_URL}/observations/`;
      let params = {};
      if (patientId) params.patient = patientId;
      
      const response = await axios.get(url, { params });
      setObservations(response.data.results || response.data);
      setError(null);
    } catch (err) {
      setError('Failed to fetch observations');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  const fetchPatientObservations = async (patientId) => {
    setLoading(true);
    try {
      const response = await axios.get(`${API_BASE_URL}/patients/${patientId}/observations/`);
      setObservations(response.data);
      setError(null);
    } catch (err) {
      setError('Failed to fetch patient observations');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchPatients();
    // eslint-disable-next-line
  }, []);

  const handleSelectPatient = (patient) => {
    setSelectedPatient(patient);
    setActiveTab('details');
    fetchPatientObservations(patient.id);
  };

  const handleCreatePatient = async (patientData) => {
    try {
      const response = await axios.post(`${API_BASE_URL}/patients/`, patientData);
      setPatients([...patients, response.data]);
      setShowPatientForm(false);
      setError(null);
    } catch (err) {
      setError('Failed to create patient');
      console.error(err);
    }
  };

  const handleCreateObservation = async (observationData) => {
    try {
      await axios.post(`${API_BASE_URL}/observations/`, observationData);
      if (selectedPatient) {
        fetchPatientObservations(selectedPatient.id);
      } else {
        fetchObservations();
      }
      setShowObservationForm(false);
      setError(null);
    } catch (err) {
      setError('Failed to create observation');
      console.error(err);
    }
  };

  const handleDeletePatient = async (patientId) => {
    if (window.confirm('Are you sure you want to delete this patient?')) {
      try {
        await axios.delete(`${API_BASE_URL}/patients/${patientId}/`);
        setPatients(patients.filter(p => p.id !== patientId));
        if (selectedPatient?.id === patientId) {
          setSelectedPatient(null);
          setActiveTab('patients');
        }
        setError(null);
      } catch (err) {
        setError('Failed to delete patient');
        console.error(err);
      }
    }
  };

  const handleDeleteObservation = async (observationId) => {
    if (window.confirm('Are you sure you want to delete this observation?')) {
      try {
        await axios.delete(`${API_BASE_URL}/observations/${observationId}/`);
        if (selectedPatient) {
          fetchPatientObservations(selectedPatient.id);
        } else {
          fetchObservations();
        }
        setError(null);
      } catch (err) {
        setError('Failed to delete observation');
        console.error(err);
      }
    }
  };

  const menuItems = [
    { id: 'patients', label: 'Patients', icon: <FiUsers /> },
    { id: 'observations', label: 'Observations', icon: <FiActivity /> },
    { id: 'practitioners', label: 'Practitioners', icon: <FaUserMd /> },
    { id: 'appointments', label: 'Appointments', icon: <FiCalendar /> },
    { id: 'medications', label: 'Medications', icon: <FaPills /> },
    { id: 'alerts', label: 'Alerts', icon: <FiAlertCircle /> },
    { id: 'analytics', label: 'Analytics', icon: <FiPieChart /> },
  ];

  return (
    <div className="App">
      {/* Sidebar Navigation */}
      <aside className="sidebar">
        <div className="sidebar-header">
          <FiHeart className="sidebar-header-icon" />
          <h1>MediTech</h1>
        </div>
        <nav className="nav-menu">
          {menuItems.map(item => (
            <button
              key={item.id}
              className={`nav-item ${activeTab === item.id ? 'active' : ''}`}
              onClick={() => {
                setActiveTab(item.id);
                if (item.id === 'patients') fetchPatients();
                if (item.id === 'observations') fetchObservations();
              }}
            >
              <span className="nav-icon">{item.icon}</span>
              {item.label}
            </button>
          ))}
          {selectedPatient && (
            <button
              className={`nav-item ${activeTab === 'details' ? 'active' : ''}`}
              onClick={() => setActiveTab('details')}
            >
              <span className="nav-icon"><FiUser /></span>
              Patient Info
            </button>
          )}
        </nav>
      </aside>

      {/* Main Content Area */}
      <main className="main-content">
        <header className="topbar">
          <h2>
            {activeTab === 'patients' && 'Patient Management'}
            {activeTab === 'observations' && 'Clinical Observations'}
            {activeTab === 'practitioners' && 'Practitioners Staff'}
            {activeTab === 'appointments' && 'Schedule Appointments'}
            {activeTab === 'medications' && 'Prescribed Medications'}
            {activeTab === 'alerts' && 'System Alerts'}
            {activeTab === 'analytics' && 'Health Analytics'}
            {activeTab === 'details' && 'Patient Profile'}
          </h2>
          <div className="user-profile">
            <div className="user-avatar">
              JM
            </div>
            <span style={{ fontWeight: 600, fontSize: '0.95rem' }}>Dr. John Miller</span>
          </div>
        </header>

        <div className="content-area">
          {error && (
            <div className="error-banner">
              <span><FiAlertCircle style={{marginRight: '8px', position: 'relative', top: '2px'}}/> {error}</span>
              <button onClick={() => setError(null)}>&times;</button>
            </div>
          )}

          {/* PATIENTS TAB */}
          {activeTab === 'patients' && (
            <div className="section fade-in">
              <div className="section-header">
                <div>
                  <h3 style={{color: 'var(--text-secondary)', fontSize: '1rem', fontWeight: 500, marginBottom: '4px'}}>Overview</h3>
                  <h2>Patient Database</h2>
                </div>
                <button
                  className="btn btn-primary"
                  onClick={() => setShowPatientForm(true)}
                >
                  <FiPlus /> Add Patient
                </button>
              </div>

              <div className="search-container">
                <FiSearch className="search-icon" />
                <input
                  type="text"
                  placeholder="Search by family name..."
                  value={searchTerm}
                  onChange={(e) => {
                    setSearchTerm(e.target.value);
                    if (e.target.value) fetchPatients();
                  }}
                />
              </div>

              {loading ? (
                <div className="loader-container">
                  <div className="spinner"></div>
                </div>
              ) : patients.length === 0 ? (
                <div className="empty-state">
                  <FiUsers className="empty-icon" />
                  <p>No patients found. Add a patient to get started.</p>
                </div>
              ) : (
                <div className="patient-grid">
                  {patients.map(patient => (
                    <div 
                      key={patient.id} 
                      className={`patient-card ${selectedPatient?.id === patient.id ? 'selected' : ''}`}
                      onClick={() => handleSelectPatient(patient)}
                    >
                      <div className="patient-card-header">
                        <div className="patient-avatar">
                          {patient.name?.[0]?.given?.[0]?.[0] || 'U'}
                        </div>
                        <button 
                          className="btn btn-sm btn-danger"
                          onClick={(e) => {
                            e.stopPropagation();
                            handleDeletePatient(patient.id);
                          }}
                        >
                          <FiTrash2 />
                        </button>
                      </div>
                      <div className="patient-info">
                        <h3>{patient.name?.[0]?.family || 'N/A'}, {patient.name?.[0]?.given?.[0] || ''}</h3>
                        <div className="patient-meta">
                          <span className="meta-item"><FiCalendar className="meta-icon" /> {patient.birthDate || 'Unknown DOB'}</span>
                          <span className="meta-item"><FiUser className="meta-icon" /> {patient.gender || 'Unknown Gender'}</span>
                        </div>
                      </div>
                    </div>
                  ))}
                </div>
              )}
            </div>
          )}

          {/* OBSERVATIONS TAB */}
          {activeTab === 'observations' && (
            <div className="section fade-in">
              <div className="section-header">
                <div>
                  <h3 style={{color: 'var(--text-secondary)', fontSize: '1rem', fontWeight: 500, marginBottom: '4px'}}>Metrics</h3>
                  <h2>All Observations</h2>
                </div>
                <button
                  className="btn btn-primary"
                  onClick={() => setShowObservationForm(true)}
                >
                  <FiPlus /> New Observation
                </button>
              </div>

              {loading ? (
                <div className="loader-container"><div className="spinner"></div></div>
              ) : observations.length === 0 ? (
                <div className="empty-state">
                  <FiActivity className="empty-icon" />
                  <p>No observations recorded yet.</p>
                </div>
              ) : (
                <div className="table-container">
                  <table className="custom-table">
                    <thead>
                      <tr>
                        <th>Type</th>
                        <th>Value</th>
                        <th>Unit</th>
                        <th>Date</th>
                        <th>Actions</th>
                      </tr>
                    </thead>
                    <tbody>
                      {observations.map(obs => (
                        <tr key={obs.id}>
                          <td style={{fontWeight: 500}}>{obs.code?.coding?.[0]?.display || obs.observation_type || 'N/A'}</td>
                          <td><span className="badge">{obs.valueQuantity?.value || 'N/A'}</span></td>
                          <td>{obs.valueQuantity?.unit || 'N/A'}</td>
                          <td>{new Date(obs.effectiveDateTime).toLocaleDateString()}</td>
                          <td>
                            <button className="btn btn-sm btn-danger" onClick={() => handleDeleteObservation(obs.id)}>
                              <FiTrash2 /> Delete
                            </button>
                          </td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              )}
            </div>
          )}

          {/* PATIENT DETAILS */}
          {activeTab === 'details' && selectedPatient && (
            <div className="section fade-in">
              <div className="section-header">
                <div style={{display: 'flex', alignItems: 'center', gap: '16px'}}>
                  <div className="patient-avatar" style={{width: '64px', height: '64px', fontSize: '2rem'}}>
                    {selectedPatient.name?.[0]?.given?.[0]?.[0] || 'U'}
                  </div>
                  <div>
                    <h2 style={{fontSize: '2rem'}}>{selectedPatient.name?.[0]?.given?.[0] || ''} {selectedPatient.name?.[0]?.family || 'N/A'}</h2>
                    <span className="badge" style={{marginTop: '8px'}}>ID: {selectedPatient.identifier?.[0]?.value || selectedPatient.id || 'N/A'}</span>
                  </div>
                </div>
              </div>

              <div className="patient-details-grid">
                <div className="card">
                  <h3 style={{marginBottom: '20px', display: 'flex', alignItems: 'center', gap: '8px', color: 'var(--primary)'}}>
                    <FiUser /> Personal Information
                  </h3>
                  <div className="detail-card-row">
                    <span className="detail-label">Full Name</span>
                    <span className="detail-value">{selectedPatient.name?.[0]?.family || 'N/A'} {selectedPatient.name?.[0]?.given?.[0] || ''}</span>
                  </div>
                  <div className="detail-card-row">
                    <span className="detail-label">Gender</span>
                    <span className="detail-value" style={{textTransform: 'capitalize'}}>{selectedPatient.gender || 'N/A'}</span>
                  </div>
                  <div className="detail-card-row">
                    <span className="detail-label">Date of Birth</span>
                    <span className="detail-value">{selectedPatient.birthDate || 'N/A'}</span>
                  </div>
                </div>

                <div className="card">
                  <div className="section-header" style={{marginBottom: '20px'}}>
                    <h3 style={{margin: 0, display: 'flex', alignItems: 'center', gap: '8px', color: 'var(--primary)'}}>
                      <FiActivity /> Recent Observations
                    </h3>
                    <button className="btn btn-sm btn-secondary" onClick={() => setShowObservationForm(true)}>
                      <FiPlus /> Add
                    </button>
                  </div>

                  {loading ? (
                    <div className="loader-container"><div className="spinner"></div></div>
                  ) : observations.length > 0 ? (
                    <div className="table-container" style={{marginTop: 0}}>
                      <table className="custom-table" style={{fontSize: '0.9rem'}}>
                        <thead>
                          <tr>
                            <th>Metric</th>
                            <th>Val</th>
                            <th>Date</th>
                            <th></th>
                          </tr>
                        </thead>
                        <tbody>
                          {observations.slice(0, 5).map((obs) => (
                            <tr key={obs.id}>
                              <td style={{fontWeight: 600}}>{obs.code?.coding?.[0]?.display || obs.observation_type || 'N/A'}</td>
                              <td><span className="badge" style={{background: '#dcfce7', color: '#166534'}}>{obs.valueQuantity?.value} {obs.valueQuantity?.unit}</span></td>
                              <td>{new Date(obs.effectiveDateTime).toLocaleDateString()}</td>
                              <td style={{textAlign: 'right'}}>
                                <button className="btn btn-sm btn-danger" onClick={() => handleDeleteObservation(obs.id)} style={{padding: '4px 8px'}}>
                                  <FiTrash2 />
                                </button>
                              </td>
                            </tr>
                          ))}
                        </tbody>
                      </table>
                    </div>
                  ) : (
                    <div className="empty-state" style={{padding: '32px 16px'}}>
                      <p>No observations for this patient. Add their vitals to monitor health.</p>
                    </div>
                  )}
                </div>
              </div>
            </div>
          )}

          {/* OTHER TABS RENDER */}
          {activeTab === 'practitioners' && <PractitionerList />}
          {activeTab === 'appointments' && <AppointmentList />}
          {activeTab === 'medications' && <MedicationList />}
          {activeTab === 'alerts' && <AlertDashboard />}
          {activeTab === 'analytics' && <Analytics />}
        </div>
      </main>

      {/* MODALS */}
      {showPatientForm && (
        <>
          <div className="modal-overlay" onClick={() => setShowPatientForm(false)}></div>
          <div className="form-container">
            <div className="form-header">
              <h2>New Patient Profile</h2>
              <button className="close-btn" onClick={() => setShowPatientForm(false)}>&times;</button>
            </div>
            <PatientForm onSubmit={handleCreatePatient} onCancel={() => setShowPatientForm(false)} />
          </div>
        </>
      )}

      {showObservationForm && (
        <>
          <div className="modal-overlay" onClick={() => setShowObservationForm(false)}></div>
          <div className="form-container">
            <div className="form-header">
              <h2>Record Observation</h2>
              <button className="close-btn" onClick={() => setShowObservationForm(false)}>&times;</button>
            </div>
            <ObservationForm 
              patients={patients} 
              selectedPatient={selectedPatient} 
              onSubmit={handleCreateObservation} 
              onCancel={() => setShowObservationForm(false)} 
            />
          </div>
        </>
      )}

    </div>
  );
}

export default App;
