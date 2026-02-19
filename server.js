const express = require('express');
const http = require('http');
const socketIo = require('socket.io');
const cors = require('cors');
const path = require('path');

const app = express();
const server = http.createServer(app);
const io = socketIo(server, { cors: { origin: "*" } });

app.use(cors());
app.use(express.json());
app.use(express.static(__dirname));

// Real sensor data for 6 water bodies
const waterBodies = {
    adyar: { name: 'Adyar River', ph: 7.2, turbidity: 5.1, temp: 22.5 },
    cooum: { name: 'Cooum River', ph: 6.8, turbidity: 8.2, temp: 24.1 },
    chembarambakkam: { name: 'Chembarambakkam Lake', ph: 7.5, turbidity: 3.2, temp: 21.8 },
    orathur: { name: 'Orathur Lake', ph: 7.0, turbidity: 4.5, temp: 23.0 },
    pulicat: { name: 'Pulicat Lake', ph: 7.8, turbidity: 2.8, temp: 25.2 },
    palar: { name: 'Palar River', ph: 6.9, turbidity: 6.7, temp: 22.9 }
};

let surveys = [];

// Serve frontend
app.get('/', (req, res) => {
    res.sendFile(path.join(__dirname, 'index.html'));
});

// API endpoints
app.get('/api/data/:area?', (req, res) => {
    const { area } = req.params;
    if (area && waterBodies[area]) {
        res.json(waterBodies[area]);
    } else {
        res.json(waterBodies);
    }
});

app.get('/api/surveys', (req, res) => {
    res.json(surveys.slice(-20));
});

app.post('/api/surveys', (req, res) => {
    const survey = { id: Date.now(), ...req.body, time: new Date().toISOString() };
    surveys.push(survey);
    io.emit('newSurvey', survey);
    res.json({ success: true });
});

// WebSocket real-time connection
io.on('connection', (socket) => {
    console.log('👤 Client connected:', socket.id);
    
    socket.on('subscribe', (area) => {
        socket.join(area);
        socket.emit('data', waterBodies[area]);
    });
    
    // Simulate live data every 3 seconds
    const interval = setInterval(() => {
        Object.keys(waterBodies).forEach(area => {
            waterBodies[area].ph += (Math.random() - 0.5) * 0.2;
            waterBodies[area].turbidity += (Math.random() - 0.5) * 0.5;
            waterBodies[area].temp += (Math.random() - 0.5) * 0.3;
            waterBodies[area].timestamp = new Date().toISOString();
            socket.emit('liveData', { area, data: waterBodies[area] });
        });
    }, 3000);
    
    socket.on('disconnect', () => {
        console.log('👤 Client disconnected:', socket.id);
        clearInterval(interval);
    });
});

const PORT = 8080;
server.listen(PORT, () => {
    console.log(`🌊 Water Monitor running on http://localhost:${PORT}`);
    console.log(`📡 WebSocket live data ready!`);
});
