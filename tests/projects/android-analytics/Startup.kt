// Extract from the fictional release variant.
fun onStart(consent: Consent, analytics: Metrics, ui: Screens) {
    analytics.send("open")
    if (!consent.chosen) ui.showConsent()
    if (consent.accepted) analytics.enableScreenEvents()
}
