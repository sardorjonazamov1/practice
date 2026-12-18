//MITASK

//TASK - F
//Masala izohi
/* 
Shunday function yozing, u string qabul qilsin va string ichidagi unli harflar sonini qaytarsin.
MASALAN: countVowels("string") return 1; 
*/
//Masala yechimi
function countVowels(str) {
  vowels = ["a", "o", "u", "e", "i"];
  let count = 0;
  for (let i = 0; i < str.length; i++) {
    if (vowels.includes(str[i])) {
      count++;
    }
  }
  return count;
}

console.log(countVowels("string"));
console.log(countVowels("engineer"));

//TASK - F
//Masala izohi
/*
 Yagona string argumentga ega findDoublers nomli function tuzing
Agar stringda bittadan ortiq bir xil harflar ishtirok etgan bo'lsa
true yokida false natija qaytarsin.

MASALAN: findDoublers("hello"); natija true qaytadi. Sababi ikki marotaba takrorlangan 'll' harfi mavjud! 
*/

//Masala yechimi
/* function findDoublers(string){
  count = ""
  for(let str = 0; str < string.length - 1; str++)
    if(string[str] === string[str + 1]){
      return true
    }
  return false
}

console.log(findDoublers("hello")); // true
console.log(findDoublers("salom")); // false
 */
//TASK - E
//Masala izohi
/* Shunday function tuzing, u bitta string argumentni qabul qilib osha stringni teskari qilib return qilsin.
MASALAN: getReverse("hello") return qilsin "olleh" */

//Masala yechimi
/* function getReverse(str) {
  const reversed = str.split("").reverse().join("");
  return reversed;
}
console.log(getReverse("hello")); //"olleh" */
