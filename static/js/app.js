let players = [];
let myTeam = [];
let currentSection = 'players';

// Navigation functions
function showPlayers() {
    hideAllSections();
    document.getElementById('playersSection').classList.remove('hidden');
    currentSection = 'players';
    loadPlayers();
}

function showMyTeam() {
    hideAllSections();
    document.getElementById('teamSection').classList.remove('hidden');
    currentSection = 'team';
    loadMyTeam();
}

function showLeaderboard() {
    hideAllSections();
    document.getElementById('leaderboardSection').classList.remove('hidden');
    currentSection = 'leaderboard';
    loadLeaderboard();
}

function hideAllSections() {
    document.querySelectorAll('.section').forEach(section => {
        section.classList.add('hidden');
    });
}

// Load players
async function loadPlayers() {
    try {
        const response = await fetch('/players');
        players = await response.json();
        displayPlayers(players);
    } catch (error) {
        console.error('Error loading players:', error);
    }
}

// Display players
function displayPlayers(playersToShow) {
    const grid = document.getElementById('playersGrid');
    grid.innerHTML = '';
    
    playersToShow.forEach(player => {
        const isInTeam = myTeam.some(p => p.id === player.id);
        const card = document.createElement('div');
        card.className = 'player-card';
        card.innerHTML = `
            <div class="player-header">
                <div class="player-name">${player.name}</div>
                <div class="player-price">₹${player.price}M</div>
            </div>
            <div class="player-info">
                <div class="player-team">${player.team}</div>
                <div class="player-role">${player.role}</div>
            </div>
            <div class="player-stats">
                <div><strong>Points:</strong> ${player.points}</div>
                <div><strong>Selected:</strong> ${player.selected_by}%</div>
            </div>
            <div class="player-actions">
                ${isInTeam ? 
                    `<button class="btn-remove" onclick="removePlayer(${player.id})">
                        <i class="fas fa-minus"></i> Remove
                    </button>` :
                    `<button class="btn-add" onclick="addPlayer(${player.id})">
                        <i class="fas fa-plus"></i> Add
                    </button>`
                }
            </div>
        `;
        grid.appendChild(card);
    });
}

// Load my team
async function loadMyTeam() {
    try {
        const response = await fetch('/my-team');
        myTeam = await response.json();
        displayMyTeam();
        updateStats();
    } catch (error) {
        console.error('Error loading team:', error);
    }
}

// Display my team
function displayMyTeam() {
    const grid = document.getElementById('teamGrid');
    grid.innerHTML = '';
    
    if (myTeam.length === 0) {
        grid.innerHTML = '<p>No players in your team yet. Add some players!</p>';
        return;
    }
    
    myTeam.forEach(player => {
        const card = document.createElement('div');
        card.className = 'team-player-card';
        card.innerHTML = `
            ${player.is_captain ? '<div class="captain-badge">Captain</div>' : ''}
            ${player.is_vice_captain ? '<div class="vice-captain-badge">Vice Captain</div>' : ''}
            <div class="player-header">
                <div class="player-name">${player.name}</div>
                <div class="player-price">₹${player.price}M</div>
            </div>
            <div class="player-info">
                <div class="player-team">${player.team}</div>
                <div class="player-role">${player.role}</div>
            </div>
            <div class="player-stats">
                <div><strong>Points:</strong> ${player.points}</div>
            </div>
            <div class="player-actions">
                <button class="btn-secondary" onclick="setCaptain(${player.id}, ${!player.is_captain})">
                    ${player.is_captain ? 'Remove Captain' : 'Make Captain'}
                </button>
                <button class="btn-remove" onclick="removePlayer(${player.id})">
                    <i class="fas fa-minus"></i> Remove
                </button>
            </div>
        `;
        grid.appendChild(card);
    });
}

// Add player to team
async function addPlayer(playerId) {
    try {
        const response = await fetch('/add-player', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({player_id: playerId})
        });
        const data = await response.json();
        
        if (data.success) {
            loadMyTeam();
            if (currentSection === 'players') {
                displayPlayers(getFilteredPlayers());
            }
            showNotification('Player added successfully!', 'success');
        } else {
            showNotification(data.message, 'error');
        }
    } catch (error) {
        console.error('Error adding player:', error);
        showNotification('Error adding player', 'error');
    }
}

// Remove player from team
async function removePlayer(playerId) {
    try {
        const response = await fetch('/remove-player', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({player_id: playerId})
        });
        const data = await response.json();
        
        if (data.success) {
            loadMyTeam();
            if (currentSection === 'players') {
                displayPlayers(getFilteredPlayers());
            }
            showNotification('Player removed successfully!', 'success');
        } else {
            showNotification(data.message, 'error');
        }
    } catch (error) {
        console.error('Error removing player:', error);
        showNotification('Error removing player', 'error');
    }
}

// Set captain
async function setCaptain(playerId, isCaptain) {
    try {
        const response = await fetch('/set-captain', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({player_id: playerId, is_captain: isCaptain})
        });
        const data = await response.json();
        
        if (data.success) {
            loadMyTeam();
            showNotification(isCaptain ? 'Captain set!' : 'Captain removed!', 'success');
        }
    } catch (error) {
        console.error('Error setting captain:', error);
    }
}

// Use chip
async function useChip(chipType) {
    try {
        const response = await fetch('/use-chip', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({chip_type: chipType})
        });
        const data = await response.json();
        
        if (data.success) {
            document.getElementById(`${chipType}_status`).textContent = 'Used';
            document.getElementById(`${chipType}_status`).classList.add('used');
            showNotification(data.message, 'success');
        } else {
            showNotification(data.message, 'error');
        }
    } catch (error) {
        console.error('Error using chip:', error);
    }
}

// Load leaderboard
async function loadLeaderboard() {
    try {
        const response = await fetch('/leaderboard');
        const leaderboard = await response.json();
        displayLeaderboard(leaderboard);
    } catch (error) {
        console.error('Error loading leaderboard:', error);
    }
}

// Display leaderboard
function displayLeaderboard(leaderboard) {
    const table = document.getElementById('leaderboardTable');
    table.innerHTML = `
        <div class="leaderboard-header">
            <div>Rank</div>
            <div>Manager</div>
            <div>Team Name</div>
            <div>Points</div>
        </div>
    `;
    
    leaderboard.forEach(entry => {
        const row = document.createElement('div');
        row.className = 'leaderboard-row';
        row.innerHTML = `
            <div class="rank">${entry.rank}</div>
            <div>${entry.username}</div>
            <div>${entry.team_name}</div>
            <div><strong>${entry.points}</strong></div>
        `;
        table.appendChild(row);
    });
}

// Auto pick team
function autoPickTeam() {
    if (confirm('This will replace your current team with an auto-selected team. Continue?')) {
        // Simple auto-pick logic - select top players by points within budget
        const sortedPlayers = [...players].sort((a, b) => b.points - a.points);
        const roles = {
            'Wicket-keeper': 2,
            'Batsman': 4,
            'All-rounder': 3,
            'Bowler': 2
        };
        
        let selectedPlayers = [];
        let totalCost = 0;
        
        for (const role in roles) {
            const rolePlayers = sortedPlayers.filter(p => p.role === role);
            const needed = roles[role];
            
            for (let i = 0; i < needed && i < rolePlayers.length; i++) {
                if (totalCost + rolePlayers[i].price <= 100) {
                    selectedPlayers.push(rolePlayers[i]);
                    totalCost += rolePlayers[i].price;
                }
            }
        }
        
        // Clear current team and add selected players
        myTeam.forEach(player => removePlayer(player.id));
        selectedPlayers.forEach(player => addPlayer(player.id));
    }
}

// Filter functions
function getFilteredPlayers() {
    const teamFilter = document.getElementById('teamFilter').value;
    const roleFilter = document.getElementById('roleFilter').value;
    
    return players.filter(player => {
        const teamMatch = !teamFilter || player.team === teamFilter;
        const roleMatch = !roleFilter || player.role === roleFilter;
        return teamMatch && roleMatch;
    });
}

// Update stats
function updateStats() {
    const totalPoints = myTeam.reduce((sum, player) => sum + player.points, 0);
    const totalCost = myTeam.reduce((sum, player) => sum + player.price, 0);
    const budgetLeft = 100 - totalCost;
    
    document.getElementById('totalPoints').textContent = totalPoints;
    document.getElementById('teamSize').textContent = `${myTeam.length}/11`;
    document.getElementById('budget').textContent = `₹${budgetLeft.toFixed(1)}M`;
}

// Show notification
function showNotification(message, type) {
    const notification = document.createElement('div');
    notification.className = `notification ${type}`;
    notification.textContent = message;
    notification.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        padding: 1rem 2rem;
        border-radius: 5px;
        color: white;
        font-weight: bold;
        z-index: 10000;
        animation: slideIn 0.3s ease;
        background: ${type === 'success' ? '#28a745' : '#dc3545'};
    `;
    
    document.body.appendChild(notification);
    
    setTimeout(() => {
        notification.remove();
    }, 3000);
}

// Event listeners
document.addEventListener('DOMContentLoaded', function() {
    // Filter event listeners
    document.getElementById('teamFilter').addEventListener('change', function() {
        if (currentSection === 'players') {
            displayPlayers(getFilteredPlayers());
        }
    });
    
    document.getElementById('roleFilter').addEventListener('change', function() {
        if (currentSection === 'players') {
            displayPlayers(getFilteredPlayers());
        }
    });
    
    // Initialize with players section
    showPlayers();
});

// Add CSS animation
const style = document.createElement('style');
style.textContent = `
    @keyframes slideIn {
        from { transform: translateX(100%); opacity: 0; }
        to { transform: translateX(0); opacity: 1; }
    }
`;
document.head.appendChild(style);