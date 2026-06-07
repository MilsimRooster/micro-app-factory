const questions = [{"q": "How useful is Launch Readiness Quiz for you right now?", "a": ["Just curious", "Could help sometimes", "I would use this today"]}, {"q": "What matters most in the first version?", "a": ["clarity check", "usefulness check", "scope check"]}, {"q": "How polished should the next pass be?", "a": ["Quick draft", "Public demo", "Production-ready"]}];
let index = 0;
let score = 0;
const questionNumber = document.querySelector("#questionNumber");
const questionText = document.querySelector("#questionText");
const answers = document.querySelector("#answers");
const result = document.querySelector("#result");
const restartQuiz = document.querySelector("#restartQuiz");

function renderQuestion() {
  const item = questions[index];
  questionNumber.textContent = String(index + 1);
  questionText.textContent = item.q;
  answers.innerHTML = "";
  item.a.forEach((answer, answerIndex) => {
    const button = document.createElement("button");
    button.className = answerIndex === 0 ? "secondary" : "";
    button.textContent = answer;
    button.addEventListener("click", () => {
      score += answerIndex + 1;
      index += 1;
      if (index >= questions.length) {
        showResult();
      } else {
        renderQuestion();
      }
    });
    answers.appendChild(button);
  });
}

function showResult() {
  answers.innerHTML = "";
  questionText.textContent = "Result";
  result.hidden = false;
  const label = score >= 8 ? "High fit" : score >= 5 ? "Worth testing" : "Light curiosity";
  result.textContent = `${label}: score ${score} of 9.`;
  restartQuiz.hidden = false;
}

restartQuiz.addEventListener("click", () => {
  index = 0;
  score = 0;
  result.hidden = true;
  restartQuiz.hidden = true;
  renderQuestion();
});

renderQuestion();


