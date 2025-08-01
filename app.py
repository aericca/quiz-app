from flask import Flask, render_template, request

app = Flask(__name__)


quiz = [
    {
        'question': 'What is the capital of France?',
        'options': ['Berlin', 'Madrid', 'Paris', 'Rome'],
        'answer': 'Paris'
    },
    {
        'question': 'What is 5 + 7?',
        'options': ['10', '11', '12', '13'],
        'answer': '12'
    },
    {
        'question': 'Which language is used in web development?',
        'options': ['Python', 'HTML', 'C++', 'Java'],
        'answer': 'HTML'
    },
    {
        'question': 'Which designer is known as the "King of Fashion"?',
        'options': ['Giorgio Armani', 'Karl Lagerfeld', 'Ralph Lauren', 'Tom Ford'],
        'answer': 'Karl Lagerfeld'
    },
    {
        'question': 'What is the term for a fabric pattern with interlaced stripes forming squares?',
        'options': ['Polka dots', 'Plaid', 'Chevron', 'Paisley'],
        'answer': 'Plaid'
    },
    {
        'question': 'Which fashion capital is known as the "City of Lights"?',
        'options': ['New York', 'Milan', 'Paris', 'London'],
        'answer': 'Paris'
    },
    {
        'question': 'Which iconic shoe brand is famous for its red soles?',
        'options': ['Jimmy Choo', 'Manolo Blahnik', 'Christian Louboutin', 'Gucci'],
        'answer': 'Christian Louboutin'
    },
    {
        'question': 'What year did the "little black dress" become popular, thanks to Coco Chanel?',
        'options': ['1915', '1926', '1933', '1940'],
        'answer': '1926'
    },
    {
        'question': 'Who holds the record for the most F1 World Championships?',
        'options': ['Lewis Hamilton', 'Michael Schumacher', 'Sebastian Vettel', 'Ayrton Senna'],
        'answer': 'Michael Schumacher'
    },
    {
        'question': 'Which team does Max Verstappen currently race for?',
        'options': ['Mercedes', 'Ferrari', 'Red Bull Racing', 'McLaren'],
        'answer': 'Red Bull Racing'
    },
    {
        'question': 'In which year was the first Formula 1 World Championship held?',
        'options': ['1946', '1950', '1955', '1960'],
        'answer': '1950'
    },
    {
        'question': 'Which circuit hosts the British Grand Prix?',
        'options': ['Silverstone', 'Monza', 'Spa-Francorchamps', 'Monaco'],
        'answer': 'Silverstone'
    },
    {
        'question': 'Who was the youngest driver to win an F1 race?',
        'options': ['Sebastian Vettel', 'Max Verstappen', 'Lewis Hamilton', 'Fernando Alonso'],
        'answer': 'Max Verstappen'
    }
]

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/quiz')
def quiz_page():
    return render_template('quiz.html', quiz=quiz)

@app.route('/submit', methods=['POST'])
def submit():
    score = 0
    for i in range(len(quiz)):
        user_answer = request.form.get(f'q{i}')
        if user_answer == quiz[i]['answer']:
            score += 1
    return render_template('result.html', score=score, total=len(quiz))

if __name__ == '__main__':
    app.run(debug=True)
