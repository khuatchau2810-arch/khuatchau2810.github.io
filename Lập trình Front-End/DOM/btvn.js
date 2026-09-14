// 1. Biến trạng thái
let count = 0;

// 2. Lấy phần tử DOM
const counterEl = document.getElementById("counter");
const btnIncrease = document.getElementById("increase");
const btnDecrease = document.getElementById("decrease");
const btnReset = document.getElementById("reset");
const btnIncrease5 = document.getElementById("increase5");

// 3. Hàm render giao diện
function render() {
  counterEl.textContent = count;

  // Đổi màu theo giá trị
  counterEl.classList.remove("positive", "negative", "neutral");

  if (count > 0) {
    counterEl.classList.add("positive");
  } else if (count < 0) {
    counterEl.classList.add("negative");
  } else {
    counterEl.classList.add("neutral");
  }
}

// 4. Gắn sự kiện

btnIncrease.addEventListener("click", function () {
  count++;
  render();
});

btnDecrease.addEventListener("click", function () {
  count--;
  render();
});

btnIncrease5.addEventListener("click", function () {
  count += 5;
  render();
});

btnReset.addEventListener("click", function () {
  count = 0;
  render();
});

// 5. Render lần đầu
render();