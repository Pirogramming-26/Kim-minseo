const gameState = {
  attempts: 9,
  answer: [],
};

const inputs = document.querySelectorAll(".input-field");
const submitBtn = document.querySelector(".submit-button");
const attemptsEl = document.getElementById("attempts");
const resultsEl = document.getElementById("results");
const resultImg = document.getElementById("game-result-img");

function makeAnswer() {
  const answer = [];

  while (answer.length < 3) {
    const randomNumber = Math.floor(Math.random() * 10);

    let isUsed = false;
    for (const number of answer) {
      if (number === randomNumber) {
        isUsed = true;
      }
    }

    if (isUsed === false) {
      answer.push(randomNumber);
    }
  }

  return answer;
}

function clearInputs() {
  inputs.forEach((input) => {
    input.value = "";
  });
}

function initGame() {
  gameState.attempts = 9;
  gameState.answer = makeAnswer();

  attemptsEl.textContent = gameState.attempts;
  resultsEl.innerHTML = "";
  resultsEl.style.width = "100%";
  resultImg.setAttribute("src", "");
  submitBtn.removeAttribute("disabled");
  clearInputs();
}

function addResult(numbers, strike, ball) {
  const row = document.createElement("div");
  row.classList.add("check-result");

  let resultHtml = "";
  if (strike === 0 && ball === 0) {
    resultHtml = `<span class="num-result out">O</span>`;
  } else {
    resultHtml = `${strike} <span class="num-result strike">S</span> ${ball} <span class="num-result ball">B</span>`;
  }

  row.innerHTML = `
    <div class="left">${numbers[0]} ${numbers[1]} ${numbers[2]}</div>
    <div>:</div>
    <div class="right">${resultHtml}</div>
  `;
  resultsEl.appendChild(row);
}

function endGame(imageName) {
  resultImg.setAttribute("src", imageName);
  submitBtn.setAttribute("disabled", "");
}

function check_numbers() {
  if (inputs[0].value === "" || inputs[1].value === "" || inputs[2].value === "") {
    clearInputs();
    return;
  }

  const numbers = [
    Number(inputs[0].value),
    Number(inputs[1].value),
    Number(inputs[2].value),
  ];

  let strike = 0;
  let ball = 0;
  for (let i = 0; i < 3; i++) {
    for (let j = 0; j < 3; j++) {
      if (numbers[i] === gameState.answer[j]) {
        if (i === j) {
          strike += 1;
        } else {
          ball += 1;
        }
      }
    }
  }

  gameState.attempts -= 1;
  attemptsEl.textContent = gameState.attempts;
  addResult(numbers, strike, ball);
  clearInputs();

  if (strike === 3) {
    endGame("success.png");
  } else if (gameState.attempts === 0) {
    endGame("fail.png");
  }
}

initGame();
