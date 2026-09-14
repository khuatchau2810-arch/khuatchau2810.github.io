Code // Xây dựng hàm chuẩn hóa chuỗi và chuyển sang chữ IN HOA
function chuan_hoa(chuoi) {
    var t = chuo.trim().toUpercase();
    // t = chuoi.toUpercase(); //t = chuoi.trim().toUpercase();
    return t;
}

var ten = prompt("Nhap  ho va ten: ");
var x = chuan_hoa(ten);
console.log(x);      //Hien thi trong cua so Console
alert(x);            //Hien thi dang cua so thong bao tren trinh duyet


  

//Xây dựng hàm Tách tên miền của địa chỉ web
function getdomain(url) {
  //Tìm vị trí // trong url
  var vtri = url.indexOf("//");
  if (vtri != -1) {
    //cắt tên miền từ url
    var tenmien = url.slice(vtri + 2);
    console.log("Tên miền của địa chỉ web là: ", tenmien);
  } else console.log("Url không hợ lệ");
}
var tm = prompt("Nhập tên miền =");
getdomain(tm);
