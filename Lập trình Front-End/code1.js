$(document).ready(function () {
  var btn = document.getElementById("btn");
  btn.onclick = doihinh;
});

var id = 1;
function doihinh() {
  if (id == 1) {
    $("#img").attr("src", "./anh1.jpg");
    id = 2;
  } else {
    $("#img").attr("src", "./anh2.jpg");
    id = 1;
  }
}
