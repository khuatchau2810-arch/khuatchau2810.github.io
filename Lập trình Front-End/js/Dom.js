// var elm = document.getElementById("theh1");
// console.log("Noi dung ban dau", elm.innertext);
// elm.innerText = "Xin chao CNTT 19-10 DNU";
// console.log("Noi dung sau khi cap nhat", elm.innertext);


var soa = document.getElementById("a");
var sob = document.getElementById("b");
var tcong = document.getElementById("cong");
var ttru = document.getElementById("tru");
var tnhan = document.getElementById("nhan");
var tchia = document.getElementById("chia");
var bphuong = document.getElementById("binhphuong");
var mu = document.getElementById("somu");
var ketqua = document.getElementById("kq");

tcong.addEventListener("click", function () {
  var a = Number(soa.value);
  var b = Number(sob.value);
  ketqua.innerText = `${a} + ${b} = ${a + b}`;
});

ttru.addEventListener("click", function () {
  var a = Number(soa.value);
  var b = Number(sob.value);
  ketqua.innerText = `${a} - ${b} = ${a - b}`;
});

tnhan.addEventListener("click", function () {
  var a = Number(soa.value);
  var b = Number(sob.value);
  ketqua.innerText = `${a} * ${b} = ${a*b}`;
});

tchia.addEventListener("click", function () {
    var a = Number(soa.value);      
    var b = Number(sob.value);
    if (b != 0) {
        ketqua.innerText = `${a} / ${b} = ${a/b}`;
    } else {
        ketqua.innerText = "Không thể chia cho 0";
    }
});

bphuong.addEventListener("click", function () {    
    var a = Number(soa.value);
    ketqua.innerText = `${a}^2 = ${a*a}`;
});

mu.addEventListener("click", function () {   
    var a = Number(soa.value);
    var b = Number(sob.value);
    ketqua.innerText = `${a}^${b} = ${Math.pow(a, b)}`;
});       
   
