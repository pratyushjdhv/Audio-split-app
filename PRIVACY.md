# AudioSplit privacy policy

*Effective 30 November 2026*

This policy covers the AudioSplit app for Android, distributed on Google Play and on GitHub
at <https://github.com/pratyushjdhv/Audio-split-app>.

**In short:** AudioSplit does not collect, share or sell any personal data. It doesn't have
Android's internet permission, so it has no way to send anything anywhere. It shows no
ads, contains no analytics or tracking, and has no accounts.

## What the app uses, and why

**Sound that other apps are playing.** AudioSplit's one job is to play the sound another
app is playing on a second pair of headphones as well. It uses Android's audio playback
capture for this, which Android unlocks through two prompts:

- **The microphone permission.** Android requires it for any kind of audio capture.
  AudioSplit never records from the microphone.
- **The screen capture prompt,** shown each time sharing starts. Android groups audio
  capture under it. AudioSplit never captures, views or records the screen.

The captured sound is held in memory only for the moment it takes to play it again on
the headphones you chose. It is never saved, recorded or sent anywhere. AudioSplit's own
sounds, and apps that block capture (some streaming services do), are not captured.
Sharing runs only after you start it, shows a notification the whole time, and ends when
you tap Stop or revoke it from Android's controls.

**Your connected audio outputs.** The app lists your device's audio outputs (for example
"Bluetooth" or "USB-C headset", with their names) so you can choose where the copy goes.

**Notifications.** The app shows a notification with Pause, Resume and Stop for as long
as sharing runs.

## What is stored, and where

AudioSplit keeps its settings in its own private storage on your device:

- which headphones you chose, by type and hardware address, so they can be recognised when
  they reconnect
- the delay for each pair of headphones, and the copy volume
- the two options under Advanced
- whether the one-time test has passed

Nothing else is stored. AudioSplit itself never sends these settings anywhere. If Android
backup is turned on, Android may include them in your device backup, which Google keeps in
your Google account; the developer has no access to it. Uninstalling the app or clearing
its storage deletes them.

## Sharing with others

There is nothing to share. AudioSplit has no server and includes no third-party code that
collects data.

## Children

AudioSplit collects no data from anyone, children included.

## Changes to this policy

If this policy changes, the new version will be published at this address with a new
effective date.

## Contact

Questions about this policy: open an issue at
<https://github.com/pratyushjdhv/Audio-split-app/issues>.
