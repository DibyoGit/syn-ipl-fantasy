from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
import json
import random
from datetime import datetime, timedelta

app = Flask(__name__)
app.config['SECRET_KEY'] = 'ipl-fantasy-2024'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///ipl_fantasy.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Models
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(120), nullable=False)
    total_points = db.Column(db.Integer, default=0)
    chips_used = db.Column(db.Text, default='{}')
    team_name = db.Column(db.String(100), default='My Team')
    budget = db.Column(db.Float, default=100.0)

class Player(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    team = db.Column(db.String(50), nullable=False)
    role = db.Column(db.String(20), nullable=False)
    price = db.Column(db.Float, nullable=False)
    points = db.Column(db.Integer, default=0)
    selected_by = db.Column(db.Float, default=0.0)

class UserTeam(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    player_id = db.Column(db.Integer, db.ForeignKey('player.id'), nullable=False)
    is_captain = db.Column(db.Boolean, default=False)
    is_vice_captain = db.Column(db.Boolean, default=False)

class Match(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    team1 = db.Column(db.String(50), nullable=False)
    team2 = db.Column(db.String(50), nullable=False)
    date = db.Column(db.DateTime, nullable=False)
    status = db.Column(db.String(20), default='upcoming')

# Initialize sample data
def init_data():
    # Clear existing players and recreate with real names
    Player.query.delete()
    db.session.commit()
    
    if True:  # Always recreate players
        # Real IPL players with actual names
        real_players = [
            # CSK
            ('MS Dhoni', 'CSK', 'Wicket-keeper', 9.5),
            ('Ruturaj Gaikwad', 'CSK', 'Batsman', 8.5),
            ('Devon Conway', 'CSK', 'Batsman', 8.0),
            ('Ravindra Jadeja', 'CSK', 'All-rounder', 9.0),
            ('Moeen Ali', 'CSK', 'All-rounder', 7.5),
            ('Deepak Chahar', 'CSK', 'Bowler', 7.0),
            ('Tushar Deshpande', 'CSK', 'Bowler', 6.5),
            ('Matheesha Pathirana', 'CSK', 'Bowler', 7.0),
            ('Shivam Dube', 'CSK', 'All-rounder', 7.5),
            ('Ajinkya Rahane', 'CSK', 'Batsman', 7.0),
            ('Mustafizur Rahman', 'CSK', 'Bowler', 7.5),
            
            # MI
            ('Rohit Sharma', 'MI', 'Batsman', 9.5),
            ('Ishan Kishan', 'MI', 'Wicket-keeper', 8.5),
            ('Suryakumar Yadav', 'MI', 'Batsman', 9.0),
            ('Hardik Pandya', 'MI', 'All-rounder', 9.5),
            ('Jasprit Bumrah', 'MI', 'Bowler', 9.0),
            ('Tilak Varma', 'MI', 'Batsman', 7.5),
            ('Tim David', 'MI', 'All-rounder', 8.0),
            ('Piyush Chawla', 'MI', 'Bowler', 6.5),
            ('Gerald Coetzee', 'MI', 'Bowler', 7.0),
            ('Nehal Wadhera', 'MI', 'Batsman', 6.5),
            ('Akash Madhwal', 'MI', 'Bowler', 6.5),
            
            # RCB
            ('Virat Kohli', 'RCB', 'Batsman', 10.0),
            ('Faf du Plessis', 'RCB', 'Batsman', 8.5),
            ('Glenn Maxwell', 'RCB', 'All-rounder', 8.5),
            ('Dinesh Karthik', 'RCB', 'Wicket-keeper', 7.5),
            ('Mohammed Siraj', 'RCB', 'Bowler', 8.0),
            ('Wanindu Hasaranga', 'RCB', 'All-rounder', 8.0),
            ('Rajat Patidar', 'RCB', 'Batsman', 7.0),
            ('Harshal Patel', 'RCB', 'Bowler', 7.5),
            ('Josh Hazlewood', 'RCB', 'Bowler', 8.0),
            ('Anuj Rawat', 'RCB', 'Wicket-keeper', 6.5),
            ('Mahipal Lomror', 'RCB', 'All-rounder', 6.5),
            
            # KKR
            ('Shreyas Iyer', 'KKR', 'Batsman', 8.5),
            ('Andre Russell', 'KKR', 'All-rounder', 8.5),
            ('Sunil Narine', 'KKR', 'All-rounder', 8.0),
            ('Rinku Singh', 'KKR', 'Batsman', 7.5),
            ('Nitish Rana', 'KKR', 'Batsman', 7.5),
            ('Varun Chakaravarthy', 'KKR', 'Bowler', 7.0),
            ('Mitchell Starc', 'KKR', 'Bowler', 9.0),
            ('Phil Salt', 'KKR', 'Wicket-keeper', 8.0),
            ('Venkatesh Iyer', 'KKR', 'All-rounder', 7.0),
            ('Harshit Rana', 'KKR', 'Bowler', 6.5),
            ('Ramandeep Singh', 'KKR', 'All-rounder', 6.5),
            
            # DC
            ('Rishabh Pant', 'DC', 'Wicket-keeper', 9.0),
            ('David Warner', 'DC', 'Batsman', 8.5),
            ('Prithvi Shaw', 'DC', 'Batsman', 7.5),
            ('Axar Patel', 'DC', 'All-rounder', 8.0),
            ('Kuldeep Yadav', 'DC', 'Bowler', 7.5),
            ('Anrich Nortje', 'DC', 'Bowler', 8.0),
            ('Mukesh Kumar', 'DC', 'Bowler', 7.0),
            ('Tristan Stubbs', 'DC', 'Batsman', 7.0),
            ('Abishek Porel', 'DC', 'Wicket-keeper', 6.5),
            ('Khaleel Ahmed', 'DC', 'Bowler', 7.0),
            ('Ishant Sharma', 'DC', 'Bowler', 6.5),
            
            # PBKS
            ('Shikhar Dhawan', 'PBKS', 'Batsman', 8.0),
            ('Liam Livingstone', 'PBKS', 'All-rounder', 8.5),
            ('Jitesh Sharma', 'PBKS', 'Wicket-keeper', 7.0),
            ('Sam Curran', 'PBKS', 'All-rounder', 8.5),
            ('Kagiso Rabada', 'PBKS', 'Bowler', 8.5),
            ('Arshdeep Singh', 'PBKS', 'Bowler', 7.5),
            ('Jonny Bairstow', 'PBKS', 'Wicket-keeper', 8.0),
            ('Shahrukh Khan', 'PBKS', 'All-rounder', 7.0),
            ('Harpreet Brar', 'PBKS', 'All-rounder', 6.5),
            ('Rahul Chahar', 'PBKS', 'Bowler', 7.0),
            ('Nathan Ellis', 'PBKS', 'Bowler', 7.0),
            
            # RR
            ('Jos Buttler', 'RR', 'Wicket-keeper', 9.0),
            ('Sanju Samson', 'RR', 'Wicket-keeper', 8.5),
            ('Yashasvi Jaiswal', 'RR', 'Batsman', 8.0),
            ('Riyan Parag', 'RR', 'All-rounder', 7.0),
            ('Yuzvendra Chahal', 'RR', 'Bowler', 8.0),
            ('Trent Boult', 'RR', 'Bowler', 8.5),
            ('Ravichandran Ashwin', 'RR', 'All-rounder', 7.5),
            ('Shimron Hetmyer', 'RR', 'Batsman', 7.5),
            ('Sandeep Sharma', 'RR', 'Bowler', 7.0),
            ('Dhruv Jurel', 'RR', 'Wicket-keeper', 6.5),
            ('Avesh Khan', 'RR', 'Bowler', 7.5),
            
            # SRH
            ('Aiden Markram', 'SRH', 'Batsman', 8.0),
            ('Heinrich Klaasen', 'SRH', 'Wicket-keeper', 8.5),
            ('Abhishek Sharma', 'SRH', 'All-rounder', 7.5),
            ('Travis Head', 'SRH', 'Batsman', 8.5),
            ('Pat Cummins', 'SRH', 'Bowler', 9.0),
            ('Bhuvneshwar Kumar', 'SRH', 'Bowler', 7.5),
            ('T Natarajan', 'SRH', 'Bowler', 7.0),
            ('Nitish Kumar Reddy', 'SRH', 'All-rounder', 6.5),
            ('Abdul Samad', 'SRH', 'All-rounder', 6.5),
            ('Mayank Agarwal', 'SRH', 'Batsman', 7.0),
            ('Marco Jansen', 'SRH', 'All-rounder', 7.5),
            
            # GT
            ('Hardik Pandya', 'GT', 'All-rounder', 9.5),
            ('Shubman Gill', 'GT', 'Batsman', 8.5),
            ('Rashid Khan', 'GT', 'Bowler', 8.5),
            ('David Miller', 'GT', 'Batsman', 8.0),
            ('Mohammed Shami', 'GT', 'Bowler', 8.0),
            ('Wriddhiman Saha', 'GT', 'Wicket-keeper', 7.0),
            ('Rahul Tewatia', 'GT', 'All-rounder', 7.0),
            ('Noor Ahmad', 'GT', 'Bowler', 6.5),
            ('Vijay Shankar', 'GT', 'All-rounder', 6.5),
            ('Joshua Little', 'GT', 'Bowler', 7.0),
            ('Sai Sudharsan', 'GT', 'Batsman', 6.5),
            
            # LSG
            ('KL Rahul', 'LSG', 'Wicket-keeper', 9.0),
            ('Marcus Stoinis', 'LSG', 'All-rounder', 8.0),
            ('Nicholas Pooran', 'LSG', 'Wicket-keeper', 8.5),
            ('Quinton de Kock', 'LSG', 'Wicket-keeper', 8.0),
            ('Ravi Bishnoi', 'LSG', 'Bowler', 7.5),
            ('Mohsin Khan', 'LSG', 'Bowler', 7.0),
            ('Krunal Pandya', 'LSG', 'All-rounder', 7.5),
            ('Deepak Hooda', 'LSG', 'All-rounder', 7.0),
            ('Ayush Badoni', 'LSG', 'Batsman', 6.5),
            ('Mayank Yadav', 'LSG', 'Bowler', 6.5),
            ('Arshad Khan', 'LSG', 'Bowler', 6.5),
        ]
        
        for name, team, role, price in real_players:
            player = Player(name=name, team=team, role=role, price=price, points=random.randint(0, 150))
            db.session.add(player)
        
        db.session.commit()

@app.route('/')
def index():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    return render_template('dashboard.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        data = request.get_json()
        user = User.query.filter_by(username=data['username']).first()
        
        if user and check_password_hash(user.password_hash, data['password']):
            session['user_id'] = user.id
            session['username'] = user.username
            return jsonify({'success': True})
        return jsonify({'success': False, 'message': 'Invalid credentials'})
    
    return render_template('login.html')

@app.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    
    if User.query.filter_by(username=data['username']).first():
        return jsonify({'success': False, 'message': 'Username already exists'})
    
    user = User(
        username=data['username'],
        email=data['email'],
        password_hash=generate_password_hash(data['password'])
    )
    db.session.add(user)
    db.session.commit()
    
    return jsonify({'success': True})

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

@app.route('/players')
def get_players():
    players = Player.query.all()
    return jsonify([{
        'id': p.id,
        'name': p.name,
        'team': p.team,
        'role': p.role,
        'price': p.price,
        'points': p.points,
        'selected_by': p.selected_by
    } for p in players])

@app.route('/my-team')
def my_team():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    user_team = db.session.query(UserTeam, Player).join(Player).filter(
        UserTeam.user_id == session['user_id']
    ).all()
    
    team_data = []
    for ut, player in user_team:
        team_data.append({
            'id': player.id,
            'name': player.name,
            'team': player.team,
            'role': player.role,
            'price': player.price,
            'points': player.points,
            'is_captain': ut.is_captain,
            'is_vice_captain': ut.is_vice_captain
        })
    
    return jsonify(team_data)

@app.route('/add-player', methods=['POST'])
def add_player():
    data = request.get_json()
    player_id = data['player_id']
    
    # Check if team is full (11 players)
    current_team_size = UserTeam.query.filter_by(user_id=session['user_id']).count()
    if current_team_size >= 11:
        return jsonify({'success': False, 'message': 'Team is full'})
    
    # Check if player already in team
    existing = UserTeam.query.filter_by(user_id=session['user_id'], player_id=player_id).first()
    if existing:
        return jsonify({'success': False, 'message': 'Player already in team'})
    
    user_team = UserTeam(user_id=session['user_id'], player_id=player_id)
    db.session.add(user_team)
    db.session.commit()
    
    return jsonify({'success': True})

@app.route('/remove-player', methods=['POST'])
def remove_player():
    data = request.get_json()
    player_id = data['player_id']
    
    user_team = UserTeam.query.filter_by(user_id=session['user_id'], player_id=player_id).first()
    if user_team:
        db.session.delete(user_team)
        db.session.commit()
        return jsonify({'success': True})
    
    return jsonify({'success': False, 'message': 'Player not found in team'})

@app.route('/set-captain', methods=['POST'])
def set_captain():
    data = request.get_json()
    player_id = data['player_id']
    is_captain = data['is_captain']
    
    # Reset all captains
    UserTeam.query.filter_by(user_id=session['user_id']).update({'is_captain': False})
    
    if is_captain:
        user_team = UserTeam.query.filter_by(user_id=session['user_id'], player_id=player_id).first()
        if user_team:
            user_team.is_captain = True
    
    db.session.commit()
    return jsonify({'success': True})

@app.route('/use-chip', methods=['POST'])
def use_chip():
    data = request.get_json()
    chip_type = data['chip_type']
    
    user = User.query.get(session['user_id'])
    chips_used = json.loads(user.chips_used) if user.chips_used else {}
    
    if chip_type in chips_used:
        return jsonify({'success': False, 'message': 'Chip already used'})
    
    chips_used[chip_type] = True
    user.chips_used = json.dumps(chips_used)
    db.session.commit()
    
    return jsonify({'success': True, 'message': f'{chip_type} chip activated!'})

@app.route('/leaderboard')
def leaderboard():
    users = User.query.order_by(User.total_points.desc()).limit(50).all()
    return jsonify([{
        'rank': i + 1,
        'username': user.username,
        'team_name': user.team_name,
        'points': user.total_points
    } for i, user in enumerate(users)])

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        init_data()
    app.run(debug=True, port=5000)