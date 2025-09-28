from flask import Flask, render_template, request, redirect, url_for
from models import db, Event

app = Flask(__name__)

# SQLite config
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///events.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

# Create DB on first run
with app.app_context():
    db.create_all()

# Home - list events
@app.route('/')
def index():
    events = Event.query.all()
    return render_template('index.html', events=events)

# Create event
@app.route('/create', methods=['GET', 'POST'])
def create_event():
    if request.method == 'POST':
        new_event = Event(
            title=request.form['title'],
            description=request.form['description'],
            date=request.form['date'],
            location=request.form['location']
        )
        db.session.add(new_event)
        db.session.commit()
        return redirect(url_for('index'))
    return render_template('create_event.html')

# Event detail
@app.route('/event/<int:event_id>')
def event_detail(event_id):
    event = Event.query.get_or_404(event_id)
    return render_template('event_detail.html', event=event)

# Delete event
@app.route('/delete/<int:event_id>')
def delete_event(event_id):
    event = Event.query.get_or_404(event_id)
    db.session.delete(event)
    db.session.commit()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
