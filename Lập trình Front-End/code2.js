$(document).ready(function () {
  var btn = document.getElementById("btn");
  btn.onclick = thaydoi;
});
var id = 1;
function thaydoi() {
  if (id == 1) {
    $("#img").addClass("w2");
    id = 2;
  } else if (id == 2) {
    $("#img").addClass("w3");
    id = 3;
  } else {
    $("#img").removeClass("w3");
    $("#img").removeClass("w2");
    id = 1;
  }
}
