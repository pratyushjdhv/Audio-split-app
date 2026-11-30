# Publishing AudioSplit on Google Play

Everything the Play Console asks for, in the order it asks. The app side is done: it targets
API 36 (required for new apps and updates since 31 August 2026), draws edge to edge, ships
16 KB-aligned native code, and builds an Android App Bundle.

## 1. Build the bundle

```bash
./gradlew bundleRelease   # app/build/outputs/bundle/release/app-release.aab
```

It is signed with the key in `keystore.properties`, the same key as the GitHub APKs.
Upload the `.aab`, never the APK; Play only accepts bundles for new apps.

## 2. Before the first upload: decide on signing (can't be changed later)

Play re-signs every app it delivers. When you create the first release, the Console asks
which key it should use:

- **Recommended: "Use existing app signing key".** Upload the AudioSplit key (the Console
  walks you through Google's PEPK tool, which encrypts it for upload). Play-installed and
  GitHub-installed copies then carry the same signature, so either one updates the other
  and nobody has to uninstall to switch.
- **"Let Google create and manage my app signing key"** (the Console's default) gives the
  Play copy a different signature. Anyone with the GitHub APK would have to uninstall,
  losing their settings, to switch to Play, and GitHub releases could never update Play
  installs.

Either way, keep a backup of the `.jks` file and its passwords somewhere safe. Losing them
means no more updates for the GitHub APKs.

## 3. Things only you can do

- **Developer account.** A personal account created after November 2023 must run a
  **closed test with at least 12 testers, opted in for 14 days in a row**, before it can
  apply for production. Start that test early; it's the longest step.
- **Package name.** The app is `com.audiosplit`. Play binds the name at the first upload
  and refuses it if another developer already uses it. If that happens, the app needs a
  new `applicationId`, and existing GitHub users would have to reinstall once.
- **Contact email.** Shown publicly on the listing.
- **Graphics** (see section 5).
- **A short screen recording** for the foreground service declaration (see section 6).

## 4. Store listing text

**App name** (30 characters max):

> AudioSplit

**Short description** (80 characters max):

> Hear one video on two headphones at once, one wired and one Bluetooth, in sync.

**Full description:**

> Watching a film with someone on one phone or tablet? AudioSplit plays the same sound on
> two pairs of headphones at once: one wired pair and one Bluetooth pair.
>
> Your video app plays as normal. AudioSplit copies its sound to the second pair, live, and
> keeps the two in step. You line them up once with a delay control, and it remembers the
> setting for each pair of headphones.
>
> • Works with browsers, local video and music files, podcasts, games and most other apps
> • Pause, resume and stop from the notification without leaving your video
> • Quick Settings tile: start or pause sharing from the pull-down shade
> • A separate volume for the second pair
> • A one-time test shows in six seconds whether your device can split audio
>
> Good to know:
> • Some paid streaming apps block audio copying at the system level. No app can get
>   around that; the level meter shows straight away if an app is blocking it.
> • Whether a device sends sound to two outputs at once is up to its manufacturer's
>   software. Most do, but run the one-time test first.
> • Android asks for "screen capture" permission each time sharing starts, because it
>   groups audio capture under it. Nothing on screen is recorded.
> • Android also asks for microphone permission, which it requires for any audio capture.
>   AudioSplit never uses the microphone.
>
> Private by design: AudioSplit has no internet access, no ads, no analytics and no
> account. The sound never leaves your device.
>
> Requires Android 10 or newer.

**Category:** Music & Audio. **Tags:** pick from the Console's list (for example
"Audio" and "Headphones", if offered).

## 5. Graphics

| Asset | Requirement | File |
| --- | --- | --- |
| App icon | 512 × 512 PNG, 32-bit | [`store/icon-512.png`](store/icon-512.png) |
| Feature graphic | 1024 × 500 PNG or JPEG | [`store/feature-graphic.png`](store/feature-graphic.png) |
| Phone screenshots | 2 to 8. Each side 320 to 3840 px, and the long side no more than twice the short side | Best taken on a phone; until then [`portrait-1-sharing.png`](store/screenshots/portrait-1-sharing.png) and [`portrait-2-sync.png`](store/screenshots/portrait-2-sync.png) fit the rules |
| Tablet screenshots | Optional, but the app is built for tablets, so add some (7-inch and 10-inch) | [`tablet-1-sharing.png`](store/screenshots/tablet-1-sharing.png), [`tablet-2-sync.png`](store/screenshots/tablet-2-sync.png) |

The screenshots come from a OnePlus Pad Go (2408 × 1720) while it shared a real video. The
status bar and a picture-in-picture video in the empty margin are painted over in the app's
background colour; nothing of the app itself is edited. The portrait files are the centred
column of the same shots.

`python docs/store/make_graphics.py` (needs Pillow) redraws the icon and feature graphic.
The icon is the launcher icon, so if `ic_launcher_foreground.xml` changes, change the script
to match and run it again. Play rounds the icon's corners itself, so the file is square.

Most current phones take screenshots taller than 2:1 (1080 × 2400, for example), which
Play rejects. Crop them to 1080 × 2160, or take them on a tablet. Use real headphones
for the screenshots so the device names look right.

## 6. App content (Policy → App content)

| Section | Answer |
| --- | --- |
| Privacy policy | `https://github.com/pratyushjdhv/Audio-split-app/blob/main/PRIVACY.md` |
| App access | All functionality is available without special access |
| Ads | No, the app has no ads |
| Content rating | IARC questionnaire, category "All other app types" (utility). Answer No throughout; expect a rating of Everyone / PEGI 3 |
| Target audience | 13 and over. Including under-13 ages brings in the Families policy and extra review, for no benefit here |
| Data safety | "Does your app collect or share any of the required user data types?" **No.** Everything is processed on the device, and the app has no internet permission. Settings stay in the app's private storage |
| Advertising ID | No, the app doesn't use it |
| Government apps / Financial features / Health / News | No / None / None / No |

**Foreground service declaration.** The app uses `FOREGROUND_SERVICE_MEDIA_PROJECTION`.
Choose the media projection type and paste:

> AudioSplit plays the audio of another app (for example a video player) on a second pair
> of headphones at the same time. Android only allows this through MediaProjection audio
> playback capture, which must run in a foreground service of type mediaProjection for as
> long as the copy plays. The user starts it explicitly, accepting Android's capture
> consent each time. A notification with Pause and Stop is shown throughout, and stopping
> ends the service. If the system stopped the service, the second listener would lose the
> sound partway through.

Attach a link to a short video (YouTube unlisted or Google Drive) showing: tapping Start
sharing (or the Quick Settings tile), accepting the prompt, audio on both headphones, the
notification's Pause and Stop buttons, and Stop ending the session.

**Permissions.** `RECORD_AUDIO` isn't on Play's restricted list, so no extra form. It is
the reason the privacy policy is mandatory.

## 7. Release notes for 1.5

> First release on Google Play. Plays one app's sound on two pairs of headphones at once,
> with pause and resume from the notification and a Quick Settings tile.

## Later updates

Bump `versionCode` and `versionName` in `app/build.gradle.kts`, run `bundleRelease` for
Play and `assembleRelease` for the GitHub APK, and use the same version on both so the two
never disagree.
