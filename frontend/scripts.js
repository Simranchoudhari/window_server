// This script now dynamically fetches the active server port
// from the shared_status.json file to handle failover.

const announcementForm = document.getElementById('announcement-form');
const announcementText = document.getElementById('announcement-text');
const announcementLanguage = document.getElementById('announcement-language');
const announcementStatus = document.getElementById('announcement-status');
const statusDisplay = document.getElementById('status-display');
const activeServerDisplay = document.getElementById('active-server-display');
const submitButton = document.querySelector('button[type="submit"]');

// Global variable to store the active server port and a ready state
let activeServerPort = 5000;
let isReady = false;

// Function to fetch the active server port from the shared status file
async function fetchActiveServerPort() {
    try {
        const response = await fetch('/server/shared_status.json');
        if (!response.ok) {
            throw new Error('Failed to fetch server status.');
        }
        const status = await response.json();
        activeServerPort = status.active_port;
        activeServerDisplay.textContent = activeServerPort;
        console.log(`Active server port updated to: ${activeServerPort}`);
        return true;
    } catch (error) {
        console.error('Error fetching active server status:', error);
        return false;
    }
}

// Function to make the announcement API call
async function makeAnnouncement(event) {
    event.preventDefault();

    // Prevent submission if the system isn't ready or if the server is passive
    if (!isReady) {
        announcementStatus.textContent = 'System is not ready. Please wait...';
        announcementStatus.style.color = 'orange';
        return;
    }
    if (activeServerPort !== 5000 && activeServerPort !== 5001) {
        announcementStatus.textContent = 'Error: The current server is in passive mode. Please wait for failover or try again later.';
        announcementStatus.style.color = 'red';
        return;
    }

    const text = announcementText.value;
    const language = announcementLanguage.value;

    announcementStatus.textContent = 'Submitting announcement...';
    announcementStatus.style.color = 'blue';

    // Use the dynamically fetched active server port
    const url = `http://127.0.0.1:${activeServerPort}/api/announce`;

    const data = {
        text: text,
        language: language
    };

    try {
        const response = await fetch(url, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(data)
        });

        const result = await response.json();

        if (response.ok) {
            announcementStatus.textContent = 'Announcement successful!';
            announcementStatus.style.color = 'green';
            // Clear the input field
            announcementText.value = '';
        } else {
            throw new Error(result.error || 'Unknown error');
        }
    } catch (error) {
        announcementStatus.textContent = `Error: Could not connect to the announcement server. Details: ${error.message}`;
        announcementStatus.style.color = 'red';
    }
}

// Function to update the UI status based on server health and initialize the app
async function initializeAndMonitor() {
    const isHealthy = await fetchActiveServerPort();
    if (isHealthy) {
        statusDisplay.textContent = 'Online';
        statusDisplay.style.color = 'green';
        isReady = true;
        submitButton.disabled = false;
    } else {
        statusDisplay.textContent = 'Offline';
        statusDisplay.style.color = 'red';
        isReady = false;
        submitButton.disabled = true;
    }
}

// Event listener for the form submission
announcementForm.addEventListener('submit', makeAnnouncement);

// Initial status check and periodic polling
initializeAndMonitor();
setInterval(initializeAndMonitor, 5000); // Check every 5 seconds
