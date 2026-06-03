// ═══════════════════════════════════════════════════════
// 🔐 EXERCISE 20: The Zodiac Sign Finder
// MODULE: Logic Gates | TOPIC: Complex Conditionals, Date Logic
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// Stellara is a social astrology app with 40 million users. On signup, every
// user gets their zodiac sign displayed on their profile. Your backend function
// takes a birth month and day, maps it to one of the 12 traditional zodiac
// signs using their exact date ranges, and returns the sign with its symbol.
// The stars don't forgive off-by-one errors.
//
// 🎯 YOUR MISSION:
// 1) Variables: birthMonth = 3, birthDay = 25
// 2) Write if/else covering all 12 zodiac signs with correct date ranges:
//    Capricorn: Dec 22 - Jan 19 | Aquarius: Jan 20 - Feb 18
//    Pisces: Feb 19 - Mar 20    | Aries: Mar 21 - Apr 19
//    Taurus: Apr 20 - May 20    | Gemini: May 21 - Jun 20
//    Cancer: Jun 21 - Jul 22    | Leo: Jul 23 - Aug 22
//    Virgo: Aug 23 - Sep 22     | Libra: Sep 23 - Oct 22
//    Scorpio: Oct 23 - Nov 21   | Sagittarius: Nov 22 - Dec 21
// 3) Log: "♈ Your sign: Aries"
//
// 💡 HINT: Capricorn spans two months (Dec 22 to Jan 19) — handle it specially.
//    For other signs, check month first, then day ranges within the month.
//    Real engineers look things up — that's not cheating.
//
// ────────────────────────────────────────────────────
// ✏️  YOUR CODE BELOW:
// ────────────────────────────────────────────────────




// ═══════════════════════════════════════════════════════
// 📖 ANSWER — Only peek after you've genuinely tried!
//
//
//
//
//
//
// ────────────────────────────────────────────────────
// function getZodiac(month, day) {
//   let sign, symbol;
//
//   if ((month === 12 && day >= 22) || (month === 1 && day <= 19)) {
//     sign = "Capricorn"; symbol = "♑";
//   } else if ((month === 1 && day >= 20) || (month === 2 && day <= 18)) {
//     sign = "Aquarius";  symbol = "♒";
//   } else if ((month === 2 && day >= 19) || (month === 3 && day <= 20)) {
//     sign = "Pisces";    symbol = "♓";
//   } else if ((month === 3 && day >= 21) || (month === 4 && day <= 19)) {
//     sign = "Aries";     symbol = "♈";
//   } else if ((month === 4 && day >= 20) || (month === 5 && day <= 20)) {
//     sign = "Taurus";    symbol = "♉";
//   } else if ((month === 5 && day >= 21) || (month === 6 && day <= 20)) {
//     sign = "Gemini";    symbol = "♊";
//   } else if ((month === 6 && day >= 21) || (month === 7 && day <= 22)) {
//     sign = "Cancer";    symbol = "♋";
//   } else if ((month === 7 && day >= 23) || (month === 8 && day <= 22)) {
//     sign = "Leo";       symbol = "♌";
//   } else if ((month === 8 && day >= 23) || (month === 9 && day <= 22)) {
//     sign = "Virgo";     symbol = "♍";
//   } else if ((month === 9 && day >= 23) || (month === 10 && day <= 22)) {
//     sign = "Libra";     symbol = "♎";
//   } else if ((month === 10 && day >= 23) || (month === 11 && day <= 21)) {
//     sign = "Scorpio";   symbol = "♏";
//   } else {
//     sign = "Sagittarius"; symbol = "♐";
//   }
//
//   console.log(`${symbol} Your sign: ${sign} (born ${month}/${day})`);
// }
//
// getZodiac(3, 25);   // Aries
// getZodiac(12, 25);  // Capricorn (Dec side)
// getZodiac(1, 5);    // Capricorn (Jan side)
// getZodiac(6, 21);   // Cancer (cusp — exactly Jun 21)
// getZodiac(11, 22);  // Sagittarius
// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ Multi-month signs — Capricorn shows why some conditions span two months
// ✅ Cusp logic — boundary days like Jun 21 must be handled exactly
// ✅ Structured else-if — 12 cases in order, each fully self-contained
// ✅ Readable conditions — (month === X && day >= N) is clear and verifiable
//
// 🔗 BUILDS ON: Exercise 11-19 — all Logic Gates skills combined
// 🚀 NEXT: Exercise 21 — The Vault Cracker (Module 03: Loop Factory)
