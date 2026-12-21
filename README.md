# MONEA — Money made simple

A colorful, mobile-first personal budget tracker. Supports 12 interface languages, income, expenses, savings, optional receipt photos, loan/debt records, fixed monthly bills, savings goals, and currency-code selection. Data is saved locally in the browser/device.

## Try it
Open `index.html` in a browser or deploy the repository with GitHub Pages. On Android Chrome, open the deployed site and use **Add to Home screen**.

## Build Android APK with GitHub Actions
1. Create a GitHub repository and upload all files from this ZIP.
2. Go to **Actions** and run **Build MONEA Android APK**.
3. Download the `monea-debug-apk` artifact from the completed workflow.

The APK workflow wraps this web app with Capacitor. The app is a starter release; test the generated APK and review privacy/data backup before public publishing. Local browser data is not automatically synced between devices.


Update: includes transaction edit/delete, local-date handling, MONEA wallet icon in app header, web favicon and Android launcher icon. GitHub Actions builds with Java 21.

## Data safety
Use Settings → Backup regularly. Each GitHub debug APK may be signed with a new key, so Android can require uninstalling the old app first, which erases its data. Back up before updating, then restore.

Tests: `npm install && npm test`
