//MITASK
//TASK - E
//Masala izohi
/* Shunday function tuzing, u bitta string argumentni qabul qilib osha stringni teskari qilib return qilsin.
MASALAN: getReverse("hello") return qilsin "olleh" */

//Masala yechimi
function getReverse(str) {
  const reversed = str.split("").reverse().join("");
  return reversed;
}
console.log(getReverse("hello")); //"olleh"
