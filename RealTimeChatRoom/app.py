from flask import Flask, render_template, request, session, redirect, url_for
from flask_socketio import SocketIO, join_room, leave_room, send

app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret!'
socketio = SocketIO(app)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        username = request.form['username']
        room = request.form['room']
        # Store data in session
        session['username'] = username
        session['room'] = room
        return redirect(url_for('chat'))
    return render_template('index.html')

@app.route('/chat')
def chat():
    if 'username' in session:
        return render_template('chat.html', username=session['username'], room=session['room'])
    return redirect(url_for('index'))

# --- Socket Events ---
@socketio.on('join')
def on_join(data):
    username = data['username']
    room = data['room']
    join_room(room)
    send({'msg': f'{username} has entered the room.', 'user': 'System'}, to=room)

@socketio.on('leave')
def on_leave(data):
    username = data['username']
    room = data['room']
    leave_room(room)
    send({'msg': f'{username} has left the room.', 'user': 'System'}, to=room)

@socketio.on('message')
def handle_message(data):
    room = session.get('room')
    # Broadcast message to everyone in the room
    send({'msg': data['msg'], 'user': session.get('username')}, to=room)

if __name__ == '__main__':
    socketio.run(app, debug=True)