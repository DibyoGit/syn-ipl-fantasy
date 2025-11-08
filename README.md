# IPL Fantasy League - Office Edition

A comprehensive IPL fantasy cricket app designed for office leagues with up to 200 employees. Features an appealing UI, innovative gameplay mechanics, and FPL-style chips system.

## 🏏 Features

### Core Fantasy Features
- **Team Building**: Create your dream team with 11 players within ₹100M budget
- **Player Selection**: Choose from all IPL teams with real player data
- **Captain System**: Select captain (2x points) and vice-captain
- **Live Scoring**: Real-time points tracking and updates

### Innovative Chips System (Like FPL)
- **Triple Captain**: Captain gets 3x points instead of 2x (one-time use)
- **Bench Boost**: All 15 players score points for one gameweek
- **Free Hit**: Make unlimited transfers for one match without penalty
- **Wildcard**: Make unlimited free transfers (two per season)

### Advanced Features
- **Auto Pick**: AI-powered team selection based on player performance
- **Filters**: Filter players by team, role, price, and form
- **Leaderboard**: Real-time rankings for office competition
- **Budget Management**: Smart budget tracking and validation
- **Team Analytics**: Detailed statistics and performance metrics

### User Experience
- **Modern UI**: Clean, responsive design with gradient backgrounds
- **Mobile Friendly**: Works perfectly on all devices
- **Real-time Updates**: Live notifications and updates
- **User Authentication**: Secure login system for office users

## 🚀 Quick Start

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the App**
   ```bash
   python app.py
   ```
   Or simply double-click `run.bat`

3. **Access the App**
   Open your browser and go to: `http://localhost:5000`

## 🎮 How to Play

### Getting Started
1. **Register**: Create your account with username and email
2. **Build Team**: Select 11 players within ₹100M budget
   - 2 Wicket-keepers
   - 4 Batsmen  
   - 3 All-rounders
   - 2 Bowlers
3. **Set Captain**: Choose captain and vice-captain
4. **Use Chips**: Strategically use power chips for maximum points

### Scoring System
- **Runs**: 1 point per run
- **Boundaries**: 1 bonus point for 4s, 2 for 6s
- **Wickets**: 25 points for bowlers, 10 for others
- **Catches**: 8 points each
- **Captain**: 2x points (3x with Triple Captain chip)
- **Bonus Points**: For exceptional performances

### Chips Strategy
- **Triple Captain**: Use on high-scoring matches
- **Bench Boost**: When your bench players are likely to play
- **Free Hit**: For risky transfers without penalty
- **Wildcard**: Major team overhaul mid-season

## 🏢 Office League Setup

### For League Administrators
1. Set up the app on office server/network
2. Share registration link with employees
3. Monitor leaderboard and manage competitions
4. Set up prizes and recognition for winners

### League Rules
- Maximum 200 participants
- No real money involved - points only
- Weekly/match-wise competitions
- Season-long championship
- Fair play policies

## 🛠️ Technical Features

### Backend (Flask)
- SQLite database for easy deployment
- RESTful API design
- Session management
- Data validation and security

### Frontend (HTML/CSS/JS)
- Responsive design with CSS Grid/Flexbox
- Modern JavaScript (ES6+)
- Real-time updates with AJAX
- Smooth animations and transitions

### Database Schema
- Users: Authentication and profile data
- Players: IPL player information and stats
- Teams: User team compositions
- Matches: Fixture and result data

## 📱 Mobile Experience

The app is fully responsive and provides an excellent mobile experience:
- Touch-friendly interface
- Optimized layouts for small screens
- Fast loading and smooth scrolling
- Offline capability for basic features

## 🎯 Future Enhancements

- **Live Match Integration**: Real-time score updates during matches
- **Push Notifications**: Alerts for team news and deadlines
- **Advanced Analytics**: Detailed player and team statistics
- **Social Features**: Chat, leagues within leagues
- **Mobile App**: Native iOS/Android applications

## 🏆 Competition Ideas

### Weekly Contests
- Highest scoring team of the week
- Best captain choice
- Most improved team

### Season-long Championships
- Overall points leader
- Most consistent performer
- Best use of chips strategy

### Special Categories
- Best newcomer
- Department vs department
- Prediction contests

## 🔧 Customization

The app is highly customizable for your office:
- Company branding and colors
- Custom scoring rules
- Additional chip types
- Integration with office systems

## 📞 Support

For technical support or feature requests:
- Check the GitHub issues
- Contact the development team
- Office IT support for deployment

---

**Ready to dominate your office IPL fantasy league? Let the games begin! 🏏🏆**