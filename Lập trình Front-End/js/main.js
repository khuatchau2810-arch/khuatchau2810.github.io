// Nhap ten
// var ten = prompt("Nhap ten cua ban: ");

// Hien thi ten trong cua so Console
// console.log(ten);


// var a = prompt("Nhap so a =");

// if (a % 2 == 0)
//     console.log(a, "la so chan");
// else 
//     console.log(`${a} la so le`);


// var thang = prompt("Nhap thang: ");

// if (Thang <= 3)
//     console.log("Thang ", thang, "Thuoc quy 1 ");
// else if (thang <= 6)
//     console.log("Thang ", thang, "Thuoc quy 2 ");
// else if (Thang <= 9)
//     console.log("Thang ", thang, "Thuoc quy 3 ");
// else if (Thang <= 12)
//     console.log("Thang ", thang, "Thuoc quy 4 ");
// else 
//     console.log("Du lieu thang khong hop le ");


// function ktra_nhuan(n) {
//     if ((n % 4 == 0 && n % 100 ! = 0)) || (N % 400 == 0)
//         console.log(n, "La nam nhuan ");
//     else 
//         consonle.log("nam ", n, "La nam thuong ");
// }

// var nam = prompt("Nhap vao so nam: ");
// ktra_nhuan(nam);;


// let year = parseInt(prompt("Nhập năm:"));
// let month = parseInt(prompt("Nhập tháng:"));

// let days;

// // Kiểm tra năm nhuận
// let isLeapYear = (year % 400 === 0) || (year % 4 === 0 && year % 100 !== 0);

// switch (month) {
//     case 1:
//     case 3:
//     case 5:
//     case 7:
//     case 8:
//     case 10:
//     case 12:
//         days = 31;
//         break;

//     case 4:
//     case 6:
//     case 9:
//     case 11:
//         days = 30;
//         break;

//     case 2:
//         days = isLeapYear ? 29 : 28;
//         break;

//     default:
//         console.log("Tháng không hợp lệ!");
//         break;
// }

// if (days) {
//     console.log(`Tháng ${month} năm ${year} có ${days} ngày`);
// }




let height = parseFloat(prompt("Nhập chiều cao (m):"));
let weight = parseFloat(prompt("Nhập cân nặng (kg):"));

let bmi = weight / (height * height);

let result;

if (bmi < 15) {
    result = "Thân hình quá gầy";
} else if (bmi < 16) {
    result = "Thân hình gầy";
} else if (bmi < 18.5) {
    result = "Thân hình hơi gầy";
} else if (bmi < 25) {
    result = "Thân hình bình thường";
} else if (bmi < 30) {
    result = "Thân hình hơi béo";
} else if (bmi < 35) {
    result = "Thân hình béo";
} else {
    result = "Thân hình quá béo";
}

console.log(`BMI = ${bmi.toFixed(2)} → ${result}`);