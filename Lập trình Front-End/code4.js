$(document).ready(function () {
  var btn = document.getElementById("btn");
  btn.onclick = thaydoi;
});
id = 1;
function thaydoi() {
  if (id == 1) {
    $("h1").fadeIn();
    $("#btn").text("Hiện");
    id = 2;
  } else {
    $("h1").fadeOut();
    $("#btn").text("Ẩn");
    id = 1;
  }
};