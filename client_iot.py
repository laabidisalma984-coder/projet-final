"""
IoT Simulation Client - Sends periodic vital signs to the FHIR API
"""

import requests
import time
import random
from datetime import datetime, timedelta
import json


class IoTSimulator:
    """Simulates IoT devices sending vital signs data"""
    
    def __init__(self, api_base_url='http://localhost:8000'):
        self.api_base_url = api_base_url
        self.session = requests.Session()
        self.session.headers.update({'Content-Type': 'application/json'})
    
    def create_test_patient(self):
        """Create a test patient"""
        patient_data = {
            'family_name': f'IoT_Patient_{random.randint(1000, 9999)}',
            'given_name': 'Simulator',
            'gender': random.choice(['male', 'female']),
            'birth_date': '1985-06-15'
        }
        
        try:
            response = self.session.post(
                f'{self.api_base_url}/api/patients/',
                json=patient_data
            )
            if response.status_code == 201:
                patient = response.json()
                print(f"✓ Patient created: {patient['id']}")
                return patient['id']
            else:
                print(f"✗ Failed to create patient: {response.status_code}")
                return None
        except Exception as e:
            print(f"✗ Error creating patient: {e}")
            return None
    
    def send_vital_signs(self, patient_id, observation_type='heart-rate', value=None, unit=None):
        """Send vital signs observation"""
        
        # Generate realistic values based on observation type
        if observation_type == 'heart-rate':
            value = value or random.randint(60, 100)
            unit = 'bpm'
        elif observation_type == 'blood-pressure':
            value = value or random.randint(100, 140)
            unit = 'mmHg'
        elif observation_type == 'temperature':
            value = value or round(random.uniform(36.5, 37.5), 1)
            unit = '°C'
        elif observation_type == 'weight':
            value = value or random.randint(60, 100)
            unit = 'kg'
        elif observation_type == 'height':
            value = value or random.randint(160, 200)
            unit = 'cm'
        
        observation_data = {
            'patient_id': patient_id,
            'observation_type': observation_type,
            'value': value,
            'unit': unit,
            'effective_date': datetime.now().isoformat()
        }
        
        try:
            response = self.session.post(
                f'{self.api_base_url}/api/observations/',
                json=observation_data
            )
            if response.status_code == 201:
                observation = response.json()
                print(f"✓ Observation sent: {observation_type} = {value} {unit}")
                return observation
            else:
                print(f"✗ Failed to send observation: {response.status_code}")
                print(f"  Response: {response.text}")
                return None
        except Exception as e:
            print(f"✗ Error sending observation: {e}")
            return None
    
    def simulate_continuous_monitoring(self, patient_id, duration_minutes=5, interval_seconds=10):
        """Simulate continuous vital signs monitoring"""
        print(f"\n📊 Starting continuous monitoring for {duration_minutes} minutes...")
        start_time = time.time()
        end_time = start_time + (duration_minutes * 60)
        observation_types = ['heart-rate', 'temperature', 'blood-pressure']
        
        while time.time() < end_time:
            obs_type = random.choice(observation_types)
            self.send_vital_signs(patient_id, obs_type)
            print(f"⏰ Waiting {interval_seconds} seconds...")
            time.sleep(interval_seconds)
        
        print("✓ Monitoring complete")
    
    def get_patient_observations(self, patient_id):
        """Get all observations for a patient"""
        try:
            response = self.session.get(
                f'{self.api_base_url}/api/patients/{patient_id}/observations/'
            )
            if response.status_code == 200:
                observations = response.json()
                print(f"\n📋 Patient Observations (Total: {len(observations)}):")
                for obs in observations:
                    print(f"  - {obs.get('code', {}).get('coding', [{}])[0].get('display', 'Unknown')}: "
                          f"{obs.get('valueQuantity', {}).get('value')} {obs.get('valueQuantity', {}).get('unit')}")
                return observations
            else:
                print(f"✗ Failed to get observations: {response.status_code}")
                return []
        except Exception as e:
            print(f"✗ Error getting observations: {e}")
            return []
    
    def run_demo(self):
        """Run a complete demo"""
        print("=" * 60)
        print("FHIR IoT Medical API - Simulation Demo")
        print("=" * 60)
        
        # Create a test patient
        patient_id = self.create_test_patient()
        if not patient_id:
            print("Failed to create patient. Exiting.")
            return
        
        # Send some initial observations
        print("\n📤 Sending initial observations...")
        self.send_vital_signs(patient_id, 'heart-rate', 72)
        self.send_vital_signs(patient_id, 'temperature', 37.2)
        self.send_vital_signs(patient_id, 'blood-pressure', 120)
        
        # Get observations
        self.get_patient_observations(patient_id)
        
        # Optional: Start continuous monitoring
        start_continuous = input("\nStart continuous monitoring? (y/n): ").lower()
        if start_continuous == 'y':
            duration = int(input("Duration (minutes): ") or 2)
            interval = int(input("Interval (seconds): ") or 10)
            self.simulate_continuous_monitoring(patient_id, duration, interval)
        
        # Final report
        self.get_patient_observations(patient_id)
        print("\n✓ Demo completed successfully!")


def main():
    """Main function"""
    import argparse
    
    parser = argparse.ArgumentParser(description='FHIR IoT Medical API Simulator')
    parser.add_argument('--api-url', default='http://localhost:8000', help='API base URL')
    parser.add_argument('--demo', action='store_true', help='Run complete demo')
    parser.add_argument('--patient-id', help='Patient ID for sending observations')
    parser.add_argument('--observation-type', default='heart-rate', 
                       choices=['heart-rate', 'blood-pressure', 'temperature', 'weight', 'height'])
    parser.add_argument('--value', type=float, help='Observation value')
    
    args = parser.parse_args()
    
    simulator = IoTSimulator(args.api_url)
    
    if args.demo:
        simulator.run_demo()
    elif args.patient_id:
        simulator.send_vital_signs(
            args.patient_id,
            args.observation_type,
            args.value
        )
    else:
        simulator.run_demo()


if __name__ == '__main__':
    main()
