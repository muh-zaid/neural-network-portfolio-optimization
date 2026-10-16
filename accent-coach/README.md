# Say It American

A free, single-file web app for practicing an American English accent. It has no server, no account, and no API keys.

## What it does

- 10 drills for the sounds that most often give away a non-American accent: TH, V/W, flap T, American R, ship/sheep, cat/bet, open O (hot), schwa and reductions, word stress, and linking.
- **Hear / Slow** plays each item in a US English voice from your device's built-in text-to-speech.
- **Speak** records you so you can play your version right after the model, and sends your speech to the browser's built-in US English recognizer. It then shows which words were understood (green) and which were missed (red).
- Minimal pairs catch the specific mistake. If you aim for "ship" and the recognizer hears "sheep", the app tells you.
- **Daily mix** gives you your six weakest or untried items.
- **Your own sentence** lets you drill phrases from your real life.
- Progress is saved in your browser's local storage on that device only.

## Limits

- The score measures whether a US recognizer *understood* you. It does not measure how native you sound, and it can't judge stress or intonation. Playing back your recording next to the model teaches you more than the number does.
- Speech recognition works in Chrome and Edge (desktop and Android) and in Safari (iPhone and Mac). Firefox has no recognizer: listening and recording still work there, but you get no score.
- Chrome's recognizer sends your audio to Google to be transcribed. It needs an internet connection.

## Run it for free

1. **Quickest:** download `index.html` and open it in Chrome. The microphone may ask for permission every time.
2. **Best for phone use:** go to https://app.netlify.com/drop and drag the `accent-coach` folder onto the page. You get a free HTTPS link you can open on your phone and add to your home screen.
3. **GitHub Pages:** copy `index.html` into a new public repository, then turn on Settings → Pages → Deploy from branch → `main` / root.
