const taskInput = document.querySelector("#taskInput");
const completeTask = document.querySelector("#completeTask");
const clearTask = document.querySelector("#clearTask");
const completedCount = document.querySelector("#completedCount");
const statusText = document.querySelector("#statusText");
let count = Number(localStorage.getItem("microAppCount") || 0);

function render() {
  completedCount.textContent = String(count);
  statusText.textContent = count === 0
    ? "Nothing marked yet."
    : `${taskInput.value} marked done ${count} time${count === 1 ? "" : "s"}.`;
}

completeTask.addEventListener("click", () => {
  count += 1;
  localStorage.setItem("microAppCount", String(count));
  render();
});

clearTask.addEventListener("click", () => {
  count = 0;
  localStorage.removeItem("microAppCount");
  render();
});

render();


