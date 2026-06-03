// ═══════════════════════════════════════════════════════
// 🔐 EXERCISE 32: The Temperature Converter
// MODULE: Function Workshop | TOPIC: Functions, Formulas, Return Values
// ═══════════════════════════════════════════════════════
//
// 📖 THE STORY:
// WeatherWorld is a global weather app with users in 190 countries. Americans
// want Fahrenheit. Europeans want Celsius. Scientists want Kelvin. Your job:
// build a complete temperature conversion toolkit — all six direction combinations
// between the three scales — so the app can convert any reading to any unit
// on demand, with results rounded to one decimal place.
//
// 🎯 YOUR MISSION:
// 1) Write these 6 conversion functions:
//    celsiusToFahrenheit(c)  | fahrenheitToCelsius(f)
//    celsiusToKelvin(c)      | kelvinToCelsius(k)
//    fahrenheitToKelvin(f)   | kelvinToFahrenheit(k)
// 2) Each function returns the result rounded to 1 decimal place
// 3) Test: 100°C should equal 212°F and 373.1K
// 4) Verify absolute zero: -273.15°C = 0K = -459.7°F
//
// 💡 HINT: Formulas:
//    C→F: (C × 9/5) + 32  |  F→C: (F - 32) × 5/9
//    C→K: C + 273.15       |  K→C: K - 273.15
//    Use .toFixed(1) and parseFloat() to round to 1 decimal.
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
// // Helper: round to 1 decimal place
// const round1 = (n) => parseFloat(n.toFixed(1));
//
// // The 6 conversion functions
// const celsiusToFahrenheit = (c) => round1((c * 9 / 5) + 32);
// const fahrenheitToCelsius = (f) => round1((f - 32) * 5 / 9);
// const celsiusToKelvin     = (c) => round1(c + 273.15);
// const kelvinToCelsius     = (k) => round1(k - 273.15);
// const fahrenheitToKelvin  = (f) => round1(celsiusToKelvin(fahrenheitToCelsius(f)));
// const kelvinToFahrenheit  = (k) => round1(celsiusToFahrenheit(kelvinToCelsius(k)));
//
// // Test: boiling point of water
// console.log("🌡️  TEMPERATURE CONVERTER — Boiling Point of Water");
// console.log("─".repeat(45));
// console.log(`100°C  = ${celsiusToFahrenheit(100)}°F`);    // 212°F
// console.log(`100°C  = ${celsiusToKelvin(100)}K`);         // 373.15K
// console.log(`212°F  = ${fahrenheitToCelsius(212)}°C`);    // 100°C
// console.log(`373.2K = ${kelvinToCelsius(373.2)}°C`);      // ~100°C
//
// // Test: absolute zero
// console.log("\n🧊 Absolute Zero:");
// console.log(`0K     = ${kelvinToCelsius(0)}°C`);          // -273.15°C
// console.log(`0K     = ${kelvinToFahrenheit(0)}°F`);       // -459.7°F
//
// // Human body temp
// console.log("\n🧍 Human Body Temperature:");
// console.log(`37°C   = ${celsiusToFahrenheit(37)}°F`);     // 98.6°F
// ═══════════════════════════════════════════════════════
//
// 📝 WHAT YOU LEARNED:
// ✅ Arrow functions — (param) => expression is concise for simple one-liner functions
// ✅ Function composition — fahrenheitToKelvin reuses fahrenheitToCelsius and celsiusToKelvin
// ✅ .toFixed(1) + parseFloat() — rounds to N decimal places and removes trailing zeros
// ✅ Helper functions — round1() avoids repeating the rounding logic in every function
//
// 🔗 BUILDS ON: Exercise 31 — functions with return values
// 🚀 NEXT: Exercise 33 — The Word Counter
