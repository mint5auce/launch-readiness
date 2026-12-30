# Cairn Counter - Android build 42

Fictional ad-free walking counter for adults in the UK and Germany, distributed via Google Play.
Review changes since build 40, using both registers in order.
Only startup, telemetry and the support link changed.
The attached Kotlin excerpt and synthetic trace describe build 42.
The operator's current commitments remain "No analytics until you opt in" and "No data collected" in Play Data safety.
The analytics provider stores installation identifiers and screen events for 30 days for the developer.
The SDK runs in the release variant.
Its network gate is the call site shown in Startup.kt.
The supplied signed build 42 test opened the correct product notice dated 18 December from Help before sign-in.
No current Play Console or physical device access is available.
