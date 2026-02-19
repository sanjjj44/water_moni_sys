import firebase_admin
from firebase_admin import credentials, firestore
from .models import WaterBody, Report, Feedback
from datetime import datetime
import os

# Initialize Firebase (Mock setup for now)
# In production, 'serviceAccountKey.json' would be present
try:
    if os.path.exists('serviceAccountKey.json'):
        cred = credentials.Certificate('serviceAccountKey.json')
        firebase_admin.initialize_app(cred)
        db = firestore.client()
        print("[INFO] data source: Firebase Firestore")
        using_firebase = True
    else:
        raise FileNotFoundError("No service key")
except Exception as e:
    print(f"[WARN] data source: In-Memory (Mock) - {e}")
    using_firebase = False
    
    # Mock Data
    mock_water_bodies = [
        # Chennai & Nearby
        WaterBody(id='adyar', name='Adyar River (Chennai)', type='River', lat=13.004, lng=80.260, ph=7.2, turbidity=5.1, temp=22.5),
        WaterBody(id='cooum', name='Cooum River (Chennai)', type='River', lat=13.080, lng=80.270, ph=6.8, turbidity=8.2, temp=24.1),
        WaterBody(id='chembarambakkam', name='Chembarambakkam Lake', type='Lake', lat=12.940, lng=79.990, ph=7.5, turbidity=3.2, temp=21.8),
        WaterBody(id='redhills', name='Red Hills Lake', type='Lake', lat=13.1537, lng=80.1906, ph=7.3, turbidity=2.9, temp=23.0),
        WaterBody(id='marina', name='Marina Beach (Coastal)', type='Sea', lat=13.0475, lng=80.2824, ph=8.1, turbidity=4.0, temp=26.5),
        
        # Northern TN
        WaterBody(id='pulicat', name='Pulicat Lake', type='Lagoon', lat=13.400, lng=80.150, ph=7.8, turbidity=2.8, temp=25.2),
        WaterBody(id='palar', name='Palar River', type='River', lat=12.700, lng=79.900, ph=6.9, turbidity=6.7, temp=22.9),
        WaterBody(id='mettur', name='Mettur Dam (Salem)', type='Dam', lat=11.7997, lng=77.8083, ph=7.4, turbidity=3.0, temp=22.1),
        
        # Central TN
        WaterBody(id='cauvery', name='Cauvery River (Trichy)', type='River', lat=10.8505, lng=78.6856, ph=7.6, turbidity=4.2, temp=24.5),
        WaterBody(id='veeranam', name='Veeranam Lake (Cuddalore)', type='Lake', lat=11.3506, lng=79.5422, ph=7.1, turbidity=5.5, temp=23.8),
        WaterBody(id='bhavani', name='Bhavani River (Erode)', type='River', lat=11.4398, lng=77.6749, ph=7.0, turbidity=3.8, temp=21.5),
        WaterBody(id='amaravathi', name='Amaravathi River (Karur)', type='River', lat=10.9304, lng=78.0494, ph=7.2, turbidity=4.1, temp=23.3),

        # Southern TN
        WaterBody(id='vaigai', name='Vaigai River (Madurai)', type='River', lat=9.9252, lng=78.1198, ph=6.9, turbidity=7.0, temp=25.8),
        WaterBody(id='vaigai_dam', name='Vaigai Dam (Theni)', type='Dam', lat=10.0543, lng=77.5895, ph=7.3, turbidity=2.5, temp=21.0),
        WaterBody(id='thamirabarani', name='Thamirabarani (Tirunelveli)', type='River', lat=8.7139, lng=77.7567, ph=7.7, turbidity=1.8, temp=24.0),
        WaterBody(id='manimuthar', name='Manimuthar Dam', type='Dam', lat=8.6577, lng=77.4206, ph=7.4, turbidity=2.1, temp=22.4),
        WaterBody(id='dhanushkodi', name='Dhanushkodi (Rameswaram)', type='Sea', lat=9.1770, lng=79.4320, ph=8.0, turbidity=1.5, temp=27.0),
    ]
    mock_reports = []
    mock_feedback = []

def get_water_bodies():
    if using_firebase:
        docs = db.collection('water_bodies').stream()
        return [WaterBody(**doc.to_dict()) for doc in docs]
    return mock_water_bodies

def add_report(report: Report):
    report.timestamp = datetime.now().isoformat()
    if using_firebase:
        db.collection('reports').add(report.dict())
    else:
        mock_reports.insert(0, report) # Newest first
    return True

def get_reports():
    if using_firebase:
        docs = db.collection('reports').order_by('timestamp', direction=firestore.Query.DESCENDING).limit(20).stream()
        return [Report(**doc.to_dict()) for doc in docs]
    return mock_reports[:20]

def add_feedback(feedback: Feedback):
    feedback.timestamp = datetime.now().isoformat()
    if using_firebase:
        db.collection('feedback').add(feedback.dict())
    else:
        mock_feedback.insert(0, feedback)
    return True

def get_feedback():
    if using_firebase:
        docs = db.collection('feedback').order_by('timestamp', direction=firestore.Query.DESCENDING).limit(20).stream()
        return [Feedback(**doc.to_dict()) for doc in docs]
    return mock_feedback[:20]
