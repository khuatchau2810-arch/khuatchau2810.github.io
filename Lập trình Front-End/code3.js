$(Document).ready(function () {
  // di chuột vào thẻ H1 - mouseenter
  $("h1").mouseenter(function () {
    $("h1").css("color", "red");
  });
  // di chuột ra khỏi thẻ H1 - mouseleave - đổi màu xanh
  $("h1").mouseleave(function () {
    $("h1").css("color", "Green");
  });
  // click chuột vào thẻ H1 - onclick - tăng size
  $("h1").click(function () {
    $("h1").css("font-size", "40px");
  });
});
