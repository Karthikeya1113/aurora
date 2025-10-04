// Initializes the Leaflet map on the dashboard
document.addEventListener('DOMContentLoaded', () => {
    // Check if the map container exists
    if (document.getElementById('map')) {
        console.log('Initializing map...');
        // Initialize the map and set its view to Salem, Tamil Nadu, India
        // Coordinates [latitude, longitude], zoom level
        const map = L.map('map').setView([11.6643, 78.1460], 12);

        // Add a tile layer to the map. This is the background map image.
        // We'll use a dark theme from Mapbox to match our UI.
        // NOTE: You will need to replace 'YOUR_MAPBOX_ACCESS_TOKEN' with a real one
        // for this to work in production. For now, it will show a watermark.
        L.tileLayer('https://api.mapbox.com/styles/v1/mapbox/dark-v10/tiles/{z}/{x}/{y}?access_token={accessToken}', {
            attribution: '&copy; <a href="https://www.mapbox.com/about/maps/">Mapbox</a> &copy; <a href="http://www.openstreetmap.org/copyright">OpenStreetMap</a>',
            maxZoom: 18,
            accessToken: 'pk.eyJ1IjoiZ2l0aHViIiwiYSI6ImNqZ3Y3cnE4NjF6MDkyeXFzY3V3eXplMzcifQ.aFssP1prB1t30R62n24f5Q' // This is a public demo token
        }).addTo(map);

        // Add a marker for a reference point in Salem
        L.marker([11.6643, 78.1460]).addTo(map)
            .bindPopup('Salem, Tamil Nadu')
            .openPopup();
            
        console.log('Map initialized successfully.');
    }
});

